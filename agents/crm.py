"""
CRM Agent - 干系人图谱构建专家
从会议纪要、交流记录中抽取干系人实体，构建组织架构和关系图谱。
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass
import json
from loguru import logger

from shared.utils.llm import LLMProvider, get_llm
from backend.db.supabase import get_supabase


@dataclass
class ContactEntity:
    """抽取的干系人实体."""
    name: str
    title: Optional[str] = None
    department: Optional[str] = None
    tech_preference: Optional[str] = None
    bus_preference: Optional[str] = None
    reports_to: Optional[str] = None
    influence_level: int = 3
    notes: Optional[str] = None


CRM_SYSTEM_PROMPT = """你是一个专业的客户关系管理分析专家。从会议纪要或交流记录中提取干系人信息。

## 任务:
1. 识别所有提到的干系人姓名和职位
2. 分析组织架构和汇报关系
3. 提取技术偏好和业务关注点
4. 评估影响力等级 (1-5)

## 输出格式 (JSON):
{
  "contacts": [
    {
      "name": "姓名",
      "title": "职位",
      "department": "部门",
      "tech_preference": "技术偏好描述",
      "bus_preference": "业务关注点",
      "reports_to": "上级姓名",
      "influence_level": 1-5,
      "notes": "备注信息"
    }
  ],
  "organization_summary": {
    "structure": "组织架构描述",
    "decision_makers": ["决策者姓名列表"],
    "key_influencers": ["关键影响者列表"]
  },
  "action_items": ["需要跟进的事项"]
}
"""


class CRMAgent:
    """CRM Agent: 干系人图谱构建."""

    def __init__(self, llm: Optional[LLMProvider] = None):
        self.llm = llm
        self.supabase = None

    async def extract_contacts(
        self,
        text: str,
        client_id: Optional[str] = None,
        project_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        """从文本中抽取干系人信息."""
        llm = self.llm or await get_llm()

        logger.info(f"CRM Agent extracting contacts from text...")

        prompt = f"""分析以下会议纪要或交流记录，提取干系人信息:

文本内容:
{text}

请以JSON格式返回提取结果。"""

        try:
            result = await llm.generate_json(
                prompt=prompt,
                system_prompt=CRM_SYSTEM_PROMPT,
                temperature=0.3,
            )

            # 如果有client_id，将提取的联系人写入数据库
            if client_id and result.get("contacts"):
                await self._save_contacts_to_db(result["contacts"], client_id)

            return result
        except Exception as e:
            logger.error(f"Contact extraction failed: {e}")
            return {"contacts": [], "error": str(e)}

    async def _save_contacts_to_db(
        self,
        contacts: List[Dict[str, Any]],
        client_id: str,
    ) -> List[str]:
        """将干系人信息保存到数据库."""
        supabase = self.supabase or get_supabase()
        saved_ids = []

        for contact in contacts:
            try:
                # 检查是否已存在
                existing = supabase.table("contacts").select("id").eq(
                    "client_id", client_id
                ).eq("name", contact["name"]).execute()

                if existing.data:
                    # 更新现有记录
                    update_data = {
                        "title": contact.get("title"),
                        "department": contact.get("department"),
                        "tech_preference": contact.get("tech_preference"),
                        "bus_preference": contact.get("bus_preference"),
                        "influence_level": contact.get("influence_level", 3),
                    }
                    supabase.table("contacts").update(update_data).eq(
                        "id", existing.data[0]["id"]
                    ).execute()
                    saved_ids.append(existing.data[0]["id"])
                    logger.info(f"Updated contact: {contact['name']}")
                else:
                    # 创建新记录
                    insert_data = {
                        "client_id": client_id,
                        "name": contact["name"],
                        "title": contact.get("title"),
                        "department": contact.get("department"),
                        "tech_preference": contact.get("tech_preference"),
                        "bus_preference": contact.get("bus_preference"),
                        "influence_level": contact.get("influence_level", 3),
                    }
                    result = supabase.table("contacts").insert(insert_data).execute()
                    if result.data:
                        saved_ids.append(result.data[0]["id"])
                        logger.info(f"Created contact: {contact['name']}")
            except Exception as e:
                logger.error(f"Failed to save contact {contact.get('name')}: {e}")

        return saved_ids

    async def get_contact_graph(self, client_id: str) -> Dict[str, Any]:
        """获取客户的干系人关系图谱."""
        supabase = self.supabase or get_supabase()

        contacts = supabase.table("contacts").select("*").eq(
            "client_id", client_id
        ).execute()

        if not contacts.data:
            return {"contacts": [], "graph": None}

        # 构建关系图谱数据
        nodes = []
        edges = []

        for contact in contacts.data:
            nodes.append({
                "id": contact["id"],
                "name": contact["name"],
                "title": contact.get("title"),
                "department": contact.get("department"),
                "influence": contact.get("influence_level", 3),
            })

            if contact.get("reports_to"):
                edges.append({
                    "source": contact["id"],
                    "target": contact["reports_to"],
                    "type": "reports_to",
                })

        return {
            "contacts": contacts.data,
            "graph": {
                "nodes": nodes,
                "edges": edges,
            },
        }


# Singleton instance
_crm_agent: Optional[CRMAgent] = None


async def get_crm_agent() -> CRMAgent:
    """Get CRM Agent instance."""
    global _crm_agent
    if _crm_agent is None:
        _crm_agent = CRMAgent()
    return _crm_agent