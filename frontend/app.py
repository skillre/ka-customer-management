"""
KA Multi-Agent System - Streamlit Frontend Entry Point
Data dashboard and human-in-the-loop interface.
"""

import streamlit as st
from datetime import datetime
import httpx

# Page configuration
st.set_page_config(
    page_title="KA大客户经营系统",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# API base URL (will be configurable)
API_BASE_URL = st.secrets.get("API_BASE_URL", "http://localhost:8000/api")


def fetch_api(endpoint: str) -> dict | None:
    """Fetch data from backend API."""
    try:
        response = httpx.get(f"{API_BASE_URL}/{endpoint}", timeout=10.0)
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        st.error(f"API连接失败: {e}")
    return None


# ============ Sidebar Navigation ============

st.sidebar.title("🎯 KA大客户经营系统")
st.sidebar.caption("多体智能协作平台")

page = st.sidebar.radio(
    "导航",
    ["📊 驾驶舱", "👥 客户管理", "📁 项目池", "📅 日程规划", "🤖 Agent动态", "⚙️ 设置"],
)

# ============ Main Content ============

if page == "📊 驾驶舱":
    st.title("📊 全局数据驾驶舱")

    # KPI Overview
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        projects = fetch_api("projects") or []
        active_projects = len([p for p in projects if p.get("stage", 1) <= 6])
        st.metric("活跃项目", active_projects)

    with col2:
        clients = fetch_api("clients") or []
        st.metric("客户总数", len(clients))

    with col3:
        contacts = fetch_api("contacts") or []
        st.metric("干系人", len(contacts))

    with col4:
        schedules = fetch_api("schedules") or []
        pending_tasks = len([s for s in schedules if s.get("status") == "pending"])
        st.metric("待办任务", pending_tasks)

    st.divider()

    # Agent Activity Timeline
    st.subheader("🤖 Agent 动态时间轴")
    st.info("Agent活动日志将在此实时显示...")

    # Project Pipeline View
    st.subheader("📁 项目流水线概览")
    if projects:
        stage_names = {
            1: "线索", 2: "商机", 3: "POC", 4: "立项",
            5: "招投标", 6: "交付", 7: "维护"
        }
        for project in projects[:5]:
            stage = project.get("stage", 1)
            health = project.get("health_rating", "green")
            health_color = {"green": "🟢", "yellow": "🟡", "red": "🔴"}
            st.write(f"{health_color.get(health, '⚪')} **{project['name']}** - {stage_names.get(stage, '未知')}阶段")

elif page == "👥 客户管理":
    st.title("👥 客户与干系人管理")

    tab1, tab2 = st.tabs(["客户列表", "干系人图谱"])

    with tab1:
        clients = fetch_api("clients") or []
        if clients:
            st.dataframe(clients, use_container_width=True)
        else:
            st.info("暂无客户数据")

    with tab2:
        contacts = fetch_api("contacts") or []
        if contacts:
            st.dataframe(contacts, use_container_width=True)
        else:
            st.info("暂无干系人数据")

elif page == "📁 项目池":
    st.title("📁 项目池管理")

    projects = fetch_api("projects") or []
    stage_filter = st.selectbox(
        "阶段筛选",
        [None, "线索", "商机", "POC", "立项", "招投标", "交付", "维护"],
    )

    if projects:
        st.dataframe(projects, use_container_width=True)
    else:
        st.info("暂无项目数据")

elif page == "📅 日程规划":
    st.title("📅 日程规划与iCal订阅")

    schedules = fetch_api("schedules") or []

    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("任务列表")
        if schedules:
            st.dataframe(schedules, use_container_width=True)
        else:
            st.info("暂无日程数据")

    with col2:
        st.subheader("iCal订阅")
        st.markdown("**使用方式:**")
        st.code("订阅URL: /api/schedules/ical/{assignee}", language="text")
        st.info("复制订阅链接到日历应用（macOS/iOS、Outlook等）")

elif page == "🤖 Agent动态":
    st.title("🤖 Agent协作动态")

    st.info("Agent执行日志和协作状态将在此展示")

elif page == "⚙️ 设置":
    st.title("⚙️ 系统设置")
    st.info("配置项待开发...")