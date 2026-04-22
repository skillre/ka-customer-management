"""
LangGraph State Machine for KA Multi-Agent System.
完整的多Agent协作状态机定义和执行。
"""

from typing import TypedDict, List, Dict, Any, Optional
from langgraph.graph import StateGraph, END
from loguru import logger

from agents.manager import ManagerAgent, IntentResult, get_manager_agent
from agents.crm import CRMAgent, get_crm_agent
from agents.project import ProjectAgent, StageAssessment, get_project_agent
from agents.strategy import StrategyAgent, DocumentDraft, get_strategy_agent
from agents.planner import PlannerAgent, get_planner_agent


class AgentState(TypedDict):
    """多Agent协作共享状态."""
    # 输入
    user_input: str
    input_type: str  # meeting_note, command, query

    # 意图分析
    intent: Optional[str]
    confidence: float
    entities: Dict[str, Any]
    suggested_agents: List[str]

    # 任务执行
    subtasks: List[Dict[str, Any]]
    current_agent: str
    agent_history: List[str]

    # 输出
    actions_taken: List[str]
    output_message: str
    requires_approval: bool

    # 上下文
    project_id: Optional[str]
    client_id: Optional[str]
    contact_id: Optional[str]

    # 结果数据
    result_data: Dict[str, Any]

    # 错误处理
    errors: List[str]


async def manager_node(state: AgentState) -> AgentState:
    """Manager Agent节点: 意图识别与路由."""
    manager = await get_manager_agent()

    state["current_agent"] = "manager"
    state["agent_history"].append("manager")

    logger.info(f"Manager Agent processing: {state['user_input'][:50]}...")

    # 分析意图
    intent_result = await manager.analyze_intent(state["user_input"])

    state["intent"] = intent_result.intent
    state["confidence"] = intent_result.confidence
    state["entities"] = intent_result.entities
    state["suggested_agents"] = intent_result.suggested_agents

    # 从实体中提取上下文ID
    if state["entities"].get("client_name"):
        state["result_data"]["detected_client"] = state["entities"]["client_name"]
    if state["entities"].get("project_name"):
        state["result_data"]["detected_project"] = state["entities"]["project_name"]

    # 添加动作日志
    state["actions_taken"].append(
        f"Manager: 识别意图={intent_result.intent}, 置信度={intent_result.confidence:.2f}"
    )

    # 判断是否需要人工确认
    if intent_result.confidence < 0.6:
        state["requires_approval"] = True
        state["output_message"] = f"检测到意图 '{intent_result.intent}'，置信度较低，请确认是否正确。"

    return state


async def crm_node(state: AgentState) -> AgentState:
    """CRM Agent节点: 干系人抽取."""
    crm = await get_crm_agent()

    state["current_agent"] = "crm"
    state["agent_history"].append("crm")

    logger.info("CRM Agent extracting contacts...")

    # 执行干系人抽取
    result = await crm.extract_contacts(
        text=state["user_input"],
        client_id=state.get("client_id"),
        project_id=state.get("project_id"),
    )

    state["result_data"]["crm_result"] = result

    if result.get("contacts"):
        state["actions_taken"].append(
            f"CRM: 抽取到 {len(result['contacts'])} 个干系人"
        )
        state["output_message"] = f"已识别并保存 {len(result['contacts'])} 个干系人信息。"
    else:
        state["actions_taken"].append("CRM: 未发现新干系人信息")

    return state


async def project_node(state: AgentState) -> AgentState:
    """Project Agent节点: 项目状态管理."""
    project = await get_project_agent()

    state["current_agent"] = "project"
    state["agent_history"].append("project")

    logger.info("Project Agent assessing status...")

    if state.get("project_id"):
        # 评估项目阶段
        assessment = await project.assess_stage(
            project_id=state["project_id"],
            context=state.get("user_input"),
        )

        state["result_data"]["project_assessment"] = {
            "current_stage": assessment.current_stage,
            "suggested_stage": assessment.suggested_stage,
            "can_advance": assessment.can_advance,
            "blockers": assessment.blockers,
            "health": assessment.health_status,
        }

        if assessment.can_advance and assessment.suggested_stage:
            state["actions_taken"].append(
                f"Project: 建议推进到阶段 {assessment.suggested_stage}"
            )
            state["requires_approval"] = True
            state["output_message"] = f"项目可推进到下一阶段，请确认是否执行。"
        elif assessment.blockers:
            state["actions_taken"].append(
                f"Project: 发现阻碍因素: {', '.join(assessment.blockers)}"
            )
            state["output_message"] = f"项目存在阻碍: {', '.join(assessment.blockers)}"
    else:
        # 无项目上下文时，检查健康状态
        state["actions_taken"].append("Project: 无项目上下文")

    return state


async def strategy_node(state: AgentState) -> AgentState:
    """Strategy Agent节点: 文档生成."""
    strategy = await get_strategy_agent()

    state["current_agent"] = "strategy"
    state["agent_history"].append("strategy")

    logger.info("Strategy Agent generating document...")

    if state.get("project_id"):
        # 根据意图确定文档类型
        doc_type_map = {
            "generate_document": "project_proposal",
            "poc_report": "poc_report",
            "bidding": "bidding_document",
        }
        doc_type = doc_type_map.get(state["intent"], "project_proposal")

        document = await strategy.generate_document(
            project_id=state["project_id"],
            document_type=doc_type,
            custom_requirements=state["entities"].get("key_points"),
        )

        state["result_data"]["generated_document"] = {
            "title": document.title,
            "sections": document.sections,
            "preview": document.content[:500] + "...",
        }

        state["actions_taken"].append(f"Strategy: 生成文档 '{document.title}'")
        state["requires_approval"] = True
        state["output_message"] = f"已生成文档初稿 '{document.title}'，请审核后确认。"
    else:
        state["actions_taken"].append("Strategy: 无项目上下文，无法生成文档")
        state["output_message"] = "请先指定项目上下文以生成文档。"

    return state


async def planner_node(state: AgentState) -> AgentState:
    """Planner Agent节点: 日程调度."""
    planner = await get_planner_agent()

    state["current_agent"] = "planner"
    state["agent_history"].append("planner")

    logger.info("Planner Agent creating schedule...")

    if state.get("project_id"):
        # 获取团队成员信息
        team_members = state["entities"].get("team_members", ["待分配"])

        # 生成排期
        plan_result = await planner.plan_project(
            project_id=state["project_id"],
            target_date=state["entities"].get("target_date"),
            team_members=team_members,
        )

        if plan_result.get("tasks"):
            # 批量创建日程
            create_result = await planner.batch_create_schedules(
                state["project_id"],
                plan_result["tasks"],
            )

            state["result_data"]["schedule_plan"] = {
                "total_tasks": create_result["total"],
                "created_tasks": create_result["created"],
                "milestones": plan_result.get("milestones", []),
            }

            state["actions_taken"].append(
                f"Planner: 创建 {create_result['created']} 个日程任务"
            )
            state["output_message"] = f"已创建 {create_result['created']} 个待办任务，请查看日程表。"
    else:
        # 单独创建日程任务
        if state["entities"].get("dates"):
            state["actions_taken"].append("Planner: 检测到日期信息，可创建日程")
            state["output_message"] = "检测到日程相关信息，请确认是否创建任务。"

    return state


def route_from_manager(state: AgentState) -> str:
    """从Manager节点路由到下游Agent."""
    intent = state.get("intent", "")

    # 根据意图路由
    routing_map = {
        "extract_contact": "crm",
        "meeting_note": "crm",  # 会议纪要先经过CRM
        "update_project": "project",
        "check_status": "project",
        "stage_assessment": "project",
        "create_schedule": "planner",
        "generate_document": "strategy",
    }

    next_agent = routing_map.get(intent)

    # 如果需要人工确认，结束流程
    if state.get("requires_approval") and state.get("confidence", 1) < 0.6:
        return "end"

    # 如果置信度低但有多Agent建议，继续协调
    if not next_agent and state.get("suggested_agents"):
        # 返回第一个建议的Agent
        first_suggested = state["suggested_agents"][0]
        if first_suggested in ["crm", "project", "strategy", "planner"]:
            return first_suggested

    return next_agent or "end"


def create_agent_graph() -> StateGraph:
    """创建完整的Agent协作状态图."""
    graph = StateGraph(AgentState)

    # 添加节点
    graph.add_node("manager", manager_node)
    graph.add_node("crm", crm_node)
    graph.add_node("project", project_node)
    graph.add_node("strategy", strategy_node)
    graph.add_node("planner", planner_node)

    # 设置入口
    graph.set_entry_point("manager")

    # Manager路由
    graph.add_conditional_edges(
        "manager",
        route_from_manager,
        {
            "crm": "crm",
            "project": "project",
            "strategy": "strategy",
            "planner": "planner",
            "end": END,
        }
    )

    # CRM完成后回到Manager (可能需要继续处理会议纪要的其他维度)
    graph.add_edge("crm", "manager")

    # 其他Agent完成后结束
    graph.add_edge("project", END)
    graph.add_edge("strategy", END)
    graph.add_edge("planner", END)

    return graph.compile()


# 全局编译后的图实例
_agent_graph = None


async def get_agent_graph():
    """获取编译后的Agent图."""
    global _agent_graph
    if _agent_graph is None:
        _agent_graph = create_agent_graph()
    return _agent_graph


async def run_agent_workflow(
    user_input: str,
    project_id: Optional[str] = None,
    client_id: Optional[str] = None,
) -> AgentState:
    """执行完整的Agent协作流程."""
    graph = await get_agent_graph()

    initial_state: AgentState = {
        "user_input": user_input,
        "input_type": "meeting_note",
        "intent": None,
        "confidence": 0.0,
        "entities": {},
        "suggested_agents": [],
        "subtasks": [],
        "current_agent": "",
        "agent_history": [],
        "actions_taken": [],
        "output_message": "",
        "requires_approval": False,
        "project_id": project_id,
        "client_id": client_id,
        "contact_id": None,
        "result_data": {},
        "errors": [],
    }

    # 执行图
    final_state = await graph.invoke(initial_state)

    logger.info(f"Agent workflow completed. Agents used: {final_state['agent_history']}")

    return final_state