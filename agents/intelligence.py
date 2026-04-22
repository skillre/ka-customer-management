"""
Intelligence Agent - 外部情报雷达
监控招投标平台、行业政策异动，生成脱敏摘要和线索卡片。
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from datetime import datetime
import httpx
from loguru import logger

from shared.utils.llm import LLMProvider, get_llm
from shared.config import settings
from backend.db.supabase import get_supabase


@dataclass
class IntelligenceAlert:
    """情报预警."""
    source: str
    title: str
    summary: str
    relevance: str  # high, medium, low
    client_match: Optional[str] = None
    action_required: bool = False
    created_at: datetime


INTEL_SYSTEM_PROMPT = """你是一个情报分析专家。从外部信息源中提取关键信息，评估与目标客户的相关性。

## 分析维度:
1. 信息类型: 招投标公告、政策变更、行业动态、竞品动向
2. 相关性评估: 与监控客户的匹配程度
3. 紧急程度: 是否需要立即行动
4. 建议行动: 推荐的应对策略

## 输出格式 (JSON):
{
  "info_type": "信息类型",
  "title": "标题摘要",
  "summary": "详细摘要 (脱敏)",
  "relevance": "high/medium/low",
  "matched_clients": ["匹配的客户名称"],
  "action_required": true/false,
  "recommended_actions": ["建议行动列表"],
  "deadline": "关键时间节点 (如有)"
}
"""


class IntelligenceAgent:
    """Intelligence Agent: 情报监控."""

    def __init__(self, llm: Optional[LLMProvider] = None):
        self.llm = llm
        self.supabase = None
        self.tender_api_url = settings.TENDER_API_URL
        self.tender_api_key = settings.TENDER_API_KEY

    async def scan_tender_platforms(
        self,
        keywords: Optional[List[str]] = None,
    ) -> List[IntelligenceAlert]:
        """扫描招投标平台."""
        logger.info("Intelligence Agent scanning tender platforms...")

        alerts = []

        # 如果有外部API配置，调用外部接口
        if self.tender_api_url and self.tender_api_key:
            try:
                alerts = await self._fetch_external_tenders(keywords)
            except Exception as e:
                logger.error(f"External tender fetch failed: {e}")

        # 如果没有外部API或失败，使用模拟数据 (开发阶段)
        if not alerts:
            alerts = await self._generate_mock_intelligence(keywords)

        # 分析并保存情报
        for alert in alerts:
            await self._save_intelligence(alert)

        return alerts

    async def _fetch_external_tenders(
        self,
        keywords: Optional[List[str]] = None,
    ) -> List[IntelligenceAlert]:
        """从外部API获取招投标信息."""
        async with httpx.AsyncClient() as client:
            response = await client.get(
                self.tender_api_url,
                headers={"Authorization": f"Bearer {self.tender_api_key}"},
                params={"keywords": keywords or []},
                timeout=30.0,
            )
            response.raise_for_status()
            data = response.json()

            # 转换为情报格式
            alerts = []
            for item in data.get("items", []):
                alerts.append(IntelligenceAlert(
                    source="tender_api",
                    title=item.get("title"),
                    summary=item.get("summary"),
                    relevance="medium",
                    client_match=None,
                    action_required=True,
                    created_at=datetime.now(),
                ))
            return alerts

    async def _generate_mock_intelligence(
        self,
        keywords: Optional[List[str]] = None,
    ) -> List[IntelligenceAlert]:
        """生成模拟情报数据 (用于演示/测试)."""
        # 这里可以扩展为实际的网络爬虫或API调用
        mock_data = [
            IntelligenceAlert(
                source="mock_scan",
                title="某央企发布数字化转型招标公告",
                summary="项目预算约500万，要求具备云桌面和超融合能力",
                relevance="high",
                client_match="目标央企客户",
                action_required=True,
                created_at=datetime.now(),
            ),
        ]
        return mock_data

    async def analyze_intelligence(
        self,
        raw_info: str,
        monitored_clients: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """分析情报信息."""
        llm = self.llm or await get_llm()

        prompt = f"""分析以下情报信息:

信息内容:
{raw_info}

监控客户列表:
{chr(10).join(monitored_clients or ['未指定'])}

请评估相关性并给出建议行动。"""

        try:
            result = await llm.generate_json(
                prompt=prompt,
                system_prompt=INTEL_SYSTEM_PROMPT,
                temperature=0.3,
            )
            return result
        except Exception as e:
            logger.error(f"Intelligence analysis failed: {e}")
            return {"error": str(e)}

    async def _save_intelligence(self, alert: IntelligenceAlert) -> str:
        """保存情报到数据库."""
        supabase = self.supabase or get_supabase()

        # 创建线索项目
        result = supabase.table("projects").insert({
            "name": f"[线索] {alert.title}",
            "stage": 1,  # Lead阶段
            "owner": "intelligence_agent",
            "health_rating": "green",
        }).execute()

        if result.data:
            project_id = result.data[0]["id"]

            # 保存情报详情到交互记录
            supabase.table("interactions").insert({
                "project_id": project_id,
                "type": "note",
                "raw_text": alert.summary,
                "structured_data": {
                    "source": alert.source,
                    "relevance": alert.relevance,
                    "action_required": alert.action_required,
                    "created_by": "intelligence_agent",
                },
            }).execute()

            logger.info(f"Intelligence saved as project: {alert.title}")
            return project_id
        return ""

    async def get_monitored_clients(self) -> List[str]:
        """获取监控的客户列表."""
        supabase = self.supabase or get_supabase()

        result = supabase.table("clients").select("name").execute()
        return [c["name"] for c in (result.data or [])]

    async def run_periodic_scan(self) -> Dict[str, Any]:
        """执行定期扫描任务."""
        monitored_clients = await self.get_monitored_clients()
        keywords = monitored_clients  # 以客户名称为关键词搜索

        alerts = await self.scan_tender_platforms(keywords)

        return {
            "scan_time": datetime.now().isoformat(),
            "monitored_clients": len(monitored_clients),
            "alerts_found": len(alerts),
            "high_priority": sum(1 for a in alerts if a.relevance == "high"),
        }


# Singleton instance
_intelligence_agent: Optional[IntelligenceAgent] = None


async def get_intelligence_agent() -> IntelligenceAgent:
    """Get Intelligence Agent instance."""
    global _intelligence_agent
    if _intelligence_agent is None:
        _intelligence_agent = IntelligenceAgent()
    return _intelligence_agent