"""
LangGraph State Machine for KA Multi-Agent System.
Defines the state and workflow for agent collaboration.
"""

from typing import TypedDict, List, Dict, Any, Optional
from langgraph.graph import StateGraph, END


class AgentState(TypedDict):
    """Shared state for all agents in the workflow."""
    # Input
    user_input: str  # Natural language input from user
    input_type: str  # "meeting_note", "command", "query"

    # Processing
    intent: Optional[str]  # Identified intent
    entities: Dict[str, Any]  # Extracted entities
    subtasks: List[Dict[str, Any]]  # Decomposed tasks

    # Output
    actions_taken: List[str]  # Log of actions performed
    output_message: str  # Response to user
    requires_approval: bool  # Flag for HITL approval

    # Context
    project_id: Optional[str]  # Current project context
    client_id: Optional[str]  # Current client context

    # Agent tracking
    current_agent: str  # Which agent is currently active
    agent_history: List[str]  # History of agent invocations


def create_agent_graph() -> StateGraph:
    """Create the LangGraph state machine for agent workflow."""
    graph = StateGraph(AgentState)

    # Add agent nodes
    graph.add_node("manager", manager_agent)
    graph.add_node("crm", crm_agent)
    graph.add_node("project", project_agent)
    graph.add_node("strategy", strategy_agent)
    graph.add_node("planner", planner_agent)

    # Define entry point
    graph.set_entry_point("manager")

    # Define conditional routing from manager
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

    # Agent completion edges
    graph.add_edge("crm", "manager")
    graph.add_edge("project", "manager")
    graph.add_edge("strategy", "manager")
    graph.add_edge("planner", "manager")

    return graph.compile()


def route_from_manager(state: AgentState) -> str:
    """Determine which agent to invoke based on intent."""
    intent = state.get("intent", "")

    if intent in ["extract_contact", "update_contact", "build_relationship"]:
        return "crm"
    elif intent in ["check_stage", "update_project", "detect_risk"]:
        return "project"
    elif intent in ["generate_document", "search_knowledge"]:
        return "strategy"
    elif intent in ["create_schedule", "update_schedule", "plan_timeline"]:
        return "planner"
    else:
        return "end"


# ============ Agent Implementations (Stub) ============

async def manager_agent(state: AgentState) -> AgentState:
    """Manager Agent: Intent recognition and task routing."""
    # TODO: Implement with LLM
    state["current_agent"] = "manager"
    state["agent_history"].append("manager")

    # Placeholder: simple intent detection
    user_input = state["user_input"].lower()
    if "会议" in user_input or "纪要" in user_input:
        state["intent"] = "extract_contact"
        state["input_type"] = "meeting_note"
    elif "项目" in user_input:
        state["intent"] = "check_stage"
    elif "方案" in user_input or "文档" in user_input:
        state["intent"] = "generate_document"
    elif "日程" in user_input or "计划" in user_input:
        state["intent"] = "create_schedule"

    return state


async def crm_agent(state: AgentState) -> AgentState:
    """CRM Agent: Extract contacts and build relationship graph."""
    state["current_agent"] = "crm"
    state["agent_history"].append("crm")
    # TODO: Implement entity extraction and contact creation
    state["actions_taken"].append("CRM Agent: 分析干系人信息")
    return state


async def project_agent(state: AgentState) -> AgentState:
    """Project Agent: 7-stage pipeline management."""
    state["current_agent"] = "project"
    state["agent_history"].append("project")
    # TODO: Implement stage detection and risk monitoring
    state["actions_taken"].append("Project Agent: 检查项目阶段状态")
    return state


async def strategy_agent(state: AgentState) -> AgentState:
    """Strategy Agent: Document generation and RAG retrieval."""
    state["current_agent"] = "strategy"
    state["agent_history"].append("strategy")
    # TODO: Implement document generation with RAG
    state["actions_taken"].append("Strategy Agent: 生成文档初稿")
    return state


async def planner_agent(state: AgentState) -> AgentState:
    """Planner Agent: Schedule creation and iCal output."""
    state["current_agent"] = "planner"
    state["agent_history"].append("planner")
    # TODO: Implement schedule planning and iCal generation
    state["actions_taken"].append("Planner Agent: 创建日程安排")
    return state