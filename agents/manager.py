"""
Manager Agent - 意图识别与任务路由
负责接收自然语言输入，识别用户意图，并分发给下游专业Agent。
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from loguru import logger

from shared.utils.llm import LLMProvider, get_llm


@dataclass
class IntentResult:
    """意图识别结果."""
    intent: str
    confidence: float
    entities: Dict[str, Any]
    suggested_agents: List[str]
    context: Dict[str, Any]


INTENT_SYSTEM_PROMPT = """你是一个大客户经营系统的意图识别引擎。分析用户输入，识别意图并提取关键实体。

## 可能的意图类别:
- extract_contact: 提取干系人信息，更新客户关系图谱
- update_project: 更新项目状态、阶段或信息
- create_schedule: 创建日程安排或待办任务
- generate_document: 生成方案文档、报告或材料
- check_status: 查询项目、客户或团队状态
- meeting_note: 处理会议纪要，提取多维度信息
- general_query: 一般性问题或指令

## 输出格式 (JSON):
{
  "intent": "意图类别",
  "confidence": 0.0-1.0置信度,
  "entities": {
    "client_name": "客户名称",
    "project_name": "项目名称",
    "contact_names": ["干系人姓名列表"],
    "dates": ["日期列表"],
    "key_points": ["关键要点"]
  },
  "suggested_agents": ["建议调用的Agent列表"],
  "context": {
    "urgency": "high/medium/low",
    "requires_approval": true/false
  }
}
"""


class ManagerAgent:
    """Manager Agent: 总控路由."""

    def __init__(self, llm: Optional[LLMProvider] = None):
        self.llm = llm

    async def analyze_intent(self, user_input: str) -> IntentResult:
        """分析用户输入，识别意图."""
        llm = self.llm or await get_llm()

        logger.info(f"Manager Agent analyzing: {user_input[:50]}...")

        prompt = f"""分析以下用户输入，识别意图并提取实体:

用户输入:
{user_input}

请返回JSON格式的分析结果。"""

        try:
            result = await llm.generate_json(
                prompt=prompt,
                system_prompt=INTENT_SYSTEM_PROMPT,
                temperature=0.3,
            )

            return IntentResult(
                intent=result.get("intent", "general_query"),
                confidence=result.get("confidence", 0.5),
                entities=result.get("entities", {}),
                suggested_agents=result.get("suggested_agents", []),
                context=result.get("context", {}),
            )
        except Exception as e:
            logger.error(f"Intent analysis failed: {e}")
            # 降级处理: 简单关键词匹配
            return self._fallback_intent_detection(user_input)

    def _fallback_intent_detection(self, user_input: str) -> IntentResult:
        """降级意图检测 (关键词匹配)."""
        text = user_input.lower()
        entities = {}
        suggested_agents = []

        if "会议" in text or "纪要" in text:
            intent = "meeting_note"
            suggested_agents = ["crm", "project", "planner"]
        elif "干系人" in text or "联系人" in text or "客户" in text:
            intent = "extract_contact"
            suggested_agents = ["crm"]
        elif "项目" in text and ("状态" in text or "阶段" in text):
            intent = "check_status"
            suggested_agents = ["project"]
        elif "项目" in text:
            intent = "update_project"
            suggested_agents = ["project"]
        elif "日程" in text or "计划" in text or "待办" in text:
            intent = "create_schedule"
            suggested_agents = ["planner"]
        elif "方案" in text or "文档" in text or "报告" in text:
            intent = "generate_document"
            suggested_agents = ["strategy"]
        else:
            intent = "general_query"
            suggested_agents = []

        return IntentResult(
            intent=intent,
            confidence=0.6,
            entities=entities,
            suggested_agents=suggested_agents,
            context={"urgency": "medium", "requires_approval": False},
        )

    def route_to_agent(self, intent: IntentResult) -> str:
        """根据意图路由到下游Agent."""
        routing_map = {
            "extract_contact": "crm",
            "meeting_note": "crm",  # 会议纪要先经过CRM
            "update_project": "project",
            "check_status": "project",
            "create_schedule": "planner",
            "generate_document": "strategy",
        }

        primary_agent = routing_map.get(intent.intent, "end")

        # 如果置信度低或需要多Agent协作，返回manager继续协调
        if intent.confidence < 0.7 and len(intent.suggested_agents) > 1:
            return "manager"

        return primary_agent


# Singleton instance
_manager_agent: Optional[ManagerAgent] = None


async def get_manager_agent() -> ManagerAgent:
    """Get Manager Agent instance."""
    global _manager_agent
    if _manager_agent is None:
        _manager_agent = ManagerAgent()
    return _manager_agent