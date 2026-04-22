"""
Strategy Agent - 方案文档生成专家
基于历史资产和当前上下文，自动生成项目建议书、测试报告等文档初稿。
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from loguru import logger

from shared.utils.llm import LLMProvider, get_llm
from backend.db.supabase import get_supabase


@dataclass
class DocumentDraft:
    """文档初稿."""
    title: str
    document_type: str
    content: str
    sections: List[str]
    confidence: float
    sources: List[str]


DOCUMENT_SYSTEM_PROMPT = """你是一个专业的技术文档撰写专家。根据项目信息和历史资产，生成高质量的技术方案文档初稿。

## 文档类型:
- project_proposal: 项目建议书/立项申请
- poc_report: POC测试报告
- bidding_document: 招投标响应文件
- delivery_plan: 交付实施计划
- maintenance_report: 维护巡检报告

## 输出要求:
1. 结构清晰，包含标准章节
2. 内容专业，符合行业规范
3. 结合客户特点定制
4. 突出核心价值和差异化优势

## 输出格式:
直接输出文档内容，使用Markdown格式。
"""


class StrategyAgent:
    """Strategy Agent: 文档生成与知识检索."""

    def __init__(self, llm: Optional[LLMProvider] = None):
        self.llm = llm
        self.supabase = None

    async def generate_document(
        self,
        project_id: str,
        document_type: str,
        template: Optional[str] = None,
        custom_requirements: Optional[str] = None,
    ) -> DocumentDraft:
        """生成文档初稿."""
        supabase = self.supabase or get_supabase()
        llm = self.llm or await get_llm()

        logger.info(f"Strategy Agent generating {document_type} for project {project_id}")

        # 获取项目上下文
        project = supabase.table("projects").select("*, clients(*)").eq(
            "id", project_id
        ).execute()

        if not project.data:
            raise ValueError(f"Project not found: {project_id}")

        project_data = project.data[0]
        client_data = project_data.get("clients", {})

        # 搜索相关历史交互记录 (简单文本匹配，后续可改为向量检索)
        relevant_interactions = supabase.table("interactions").select("*").eq(
            "project_id", project_id
        ).limit(5).execute()

        context_parts = []
        if relevant_interactions.data:
            for interaction in relevant_interactions.data:
                if interaction.get("raw_text"):
                    context_parts.append(f"- {interaction['raw_text'][:300]}")

        # 构建生成提示
        prompt = f"""请为以下项目生成 {document_type} 文档初稿:

## 项目信息:
- 项目名称: {project_data.get('name')}
- 客户名称: {client_data.get('name', '未知')}
- 所属行业: {client_data.get('industry', '未知')}
- 当前阶段: {project_data.get('stage')}
- 预期价值: {project_data.get('expected_value')}

## 历史交互要点:
{chr(10).join(context_parts) if context_parts else '无历史记录'}

## 特殊要求:
{custom_requirements or '无特殊要求'}

请生成完整的文档初稿，使用Markdown格式。"""

        # 调用LLM生成
        content = await llm.generate(
            prompt=prompt,
            system_prompt=DOCUMENT_SYSTEM_PROMPT,
            temperature=0.5,
            max_tokens=3000,
        )

        # 解析章节结构
        sections = self._extract_sections(content)

        return DocumentDraft(
            title=f"{project_data.get('name')} - {document_type}",
            document_type=document_type,
            content=content,
            sections=sections,
            confidence=0.8,
            sources=["project_context", "historical_interactions"],
        )

    def _extract_sections(self, content: str) -> List[str]:
        """从Markdown内容中提取章节标题."""
        sections = []
        for line in content.split("\n"):
            if line.startswith("#"):
                sections.append(line.lstrip("# ").strip())
        return sections

    async def search_knowledge(
        self,
        query: str,
        project_id: Optional[str] = None,
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        """搜索历史知识库."""
        supabase = self.supabase or get_supabase()

        # 简单文本搜索 (后续可升级为向量检索)
        if project_id:
            result = supabase.table("interactions").select("id, type, raw_text, created_at").eq(
                "project_id", project_id
            ).ilike("raw_text", f"%{query}%").limit(limit).execute()
        else:
            result = supabase.table("interactions").select("id, type, raw_text, created_at, projects(name)").ilike(
                "raw_text", f"%{query}%"
            ).limit(limit).execute()

        return result.data or []

    async def save_document(
        self,
        project_id: str,
        document: DocumentDraft,
    ) -> Dict[str, Any]:
        """保存文档到交互记录."""
        supabase = self.supabase or get_supabase()

        result = supabase.table("interactions").insert({
            "project_id": project_id,
            "type": "document",
            "raw_text": document.content,
            "structured_data": {
                "document_type": document.document_type,
                "title": document.title,
                "sections": document.sections,
                "generated_by": "strategy_agent",
            },
        }).execute()

        if result.data:
            logger.info(f"Document saved: {document.title}")
            return {"success": True, "interaction_id": result.data[0]["id"]}
        return {"success": False}


# Singleton instance
_strategy_agent: Optional[StrategyAgent] = None


async def get_strategy_agent() -> StrategyAgent:
    """Get Strategy Agent instance."""
    global _strategy_agent
    if _strategy_agent is None:
        _strategy_agent = StrategyAgent()
    return _strategy_agent