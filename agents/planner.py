"""
Planner Agent - 日程计划调度专家
任务拆解、工期倒排、日程生成与iCal输出。
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from loguru import logger

from shared.utils.llm import LLMProvider, get_llm
from backend.db.supabase import get_supabase


@dataclass
class TaskItem:
    """待办任务项."""
    title: str
    description: str
    assignee: str
    start_time: datetime
    end_time: datetime
    priority: str  # high, medium, low
    dependencies: List[str] = []


PLANNER_SYSTEM_PROMPT = """你是一个专业的项目计划调度专家。根据项目目标和时间要求，生成详细的任务排期。

## 任务:
1. 分析项目阶段和里程碑
2. 拆解具体可执行的任务项
3. 分配责任人
4. 倒排工期，计算时间节点
5. 识别依赖关系

## 输出格式 (JSON):
{
  "tasks": [
    {
      "title": "任务名称",
      "description": "任务描述",
      "assignee": "责任人",
      "duration_hours": 预计小时数,
      "priority": "high/medium/low",
      "dependencies": ["依赖任务ID或名称"]
    }
  ],
  "milestones": [
    {
      "name": "里程碑名称",
      "target_date": "YYYY-MM-DD",
      "key_tasks": ["关键任务列表"]
    }
  ],
  "schedule_summary": "排期概要说明"
}
"""


class PlannerAgent:
    """Planner Agent: 日程调度与任务拆解."""

    def __init__(self, llm: Optional[LLMProvider] = None):
        self.llm = llm
        self.supabase = None

    async def plan_project(
        self,
        project_id: str,
        target_date: Optional[str] = None,
        team_members: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        """为项目生成任务排期."""
        supabase = self.supabase or get_supabase()
        llm = self.llm or await get_llm()

        logger.info(f"Planner Agent planning schedule for project {project_id}")

        # 获取项目信息
        project = supabase.table("projects").select("*").eq(
            "id", project_id
        ).execute()

        if not project.data:
            raise ValueError(f"Project not found: {project_id}")

        project_data = project.data[0]

        # 获取当前阶段对应的模板任务
        stage = project_data.get("stage", 1)
        stage_templates = self._get_stage_template(stage)

        prompt = f"""请为以下项目生成详细的任务排期:

## 项目信息:
- 项目名称: {project_data.get('name')}
- 当前阶段: {stage}
- 目标日期: {target_date or '根据阶段合理估算'}

## 可用团队成员:
{chr(10).join([f"- {m}" for m in (team_members or ['待分配')])}

## 阶段参考任务模板:
{chr(10).join(stage_templates)}

请生成JSON格式的任务排期方案。"""

        try:
            result = await llm.generate_json(
                prompt=prompt,
                system_prompt=PLANNER_SYSTEM_PROMPT,
                temperature=0.3,
            )

            # 将任务转换为时间安排
            start_date = datetime.now()
            tasks_with_time = self._assign_time_slots(
                result.get("tasks", []),
                start_date,
                target_date,
            )

            return {
                "project_id": project_id,
                "tasks": tasks_with_time,
                "milestones": result.get("milestones", []),
                "schedule_summary": result.get("schedule_summary", ""),
            }
        except Exception as e:
            logger.error(f"Planning failed: {e}")
            return {"error": str(e)}

    def _get_stage_template(self, stage: int) -> List[str]:
        """获取阶段对应的任务模板."""
        templates = {
            1: ["线索甄别", "初步接触", "需求调研"],
            2: ["需求分析", "方案初拟", "客户沟通", "干系人建档"],
            3: ["POC环境搭建", "技术验证", "测试报告编写", "客户确认"],
            4: ["立项材料准备", "流程跟进", "内部评审"],
            5: ["标书编写", "技术方案细化", "报价准备", "投标提交"],
            6: ["项目启动会", "分期实施", "进度跟踪", "验收准备"],
            7: ["巡检计划", "运维支持", "二期商机挖掘"],
        }
        return templates.get(stage, ["待规划"])

    def _assign_time_slots(
        self,
        tasks: List[Dict[str, Any]],
        start_date: datetime,
        target_date: Optional[str],
    ) -> List[Dict[str, Any]]:
        """为任务分配时间槽."""
        assigned_tasks = []
        current_time = start_date

        # 计算总工时和分配
        total_hours = sum(t.get("duration_hours", 4) for t in tasks)

        for i, task in enumerate(tasks):
            duration_hours = task.get("duration_hours", 4)

            # 计算时间槽 (考虑工作日)
            task_start = current_time
            task_end = current_time + timedelta(hours=duration_hours)

            # 跳过周末 (简化处理)
            if task_start.weekday() >= 5:
                task_start = task_start + timedelta(days=(7 - task_start.weekday()))
                task_end = task_start + timedelta(hours=duration_hours)

            assigned_tasks.append({
                "title": task.get("title"),
                "description": task.get("description", ""),
                "assignee": task.get("assignee", "待分配"),
                "start_time": task_start.isoformat(),
                "end_time": task_end.isoformat(),
                "priority": task.get("priority", "medium"),
                "dependencies": task.get("dependencies", []),
            })

            current_time = task_end

        return assigned_tasks

    async def create_schedule(
        self,
        project_id: str,
        task: Dict[str, Any],
    ) -> Dict[str, Any]:
        """创建单个日程任务."""
        supabase = self.supabase or get_supabase()

        # 生成iCal UID
        ics_uid = f"ka-{project_id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"

        result = supabase.table("schedules").insert({
            "project_id": project_id,
            "assignee": task.get("assignee", "待分配"),
            "title": task.get("title"),
            "description": task.get("description"),
            "start_time": task.get("start_time"),
            "end_time": task.get("end_time"),
            "status": "pending",
            "ics_uid": ics_uid,
        }).execute()

        if result.data:
            logger.info(f"Schedule created: {task.get('title')}")
            return {"success": True, "schedule_id": result.data[0]["id"], "ics_uid": ics_uid}
        return {"success": False}

    async def batch_create_schedules(
        self,
        project_id: str,
        tasks: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """批量创建日程任务."""
        results = []
        for task in tasks:
            result = await self.create_schedule(project_id, task)
            results.append(result)

        success_count = sum(1 for r in results if r.get("success"))
        return {
            "total": len(tasks),
            "created": success_count,
            "results": results,
        }

    async def get_week_schedule(self, assignee: str) -> List[Dict[str, Any]]:
        """获取某人的本周日程."""
        supabase = self.supabase or get_supabase()

        now = datetime.now()
        week_start = now - timedelta(days=now.weekday())
        week_end = week_start + timedelta(days=7)

        result = supabase.table("schedules").select("*").eq(
            "assignee", assignee
        ).gte("start_time", week_start.isoformat()).lt(
            "start_time", week_end.isoformat()
        ).order("start_time").execute()

        return result.data or []

    async def generate_ical_feed(self, assignee: str) -> str:
        """生成iCal订阅内容."""
        from backend.services.icalendar import generate_ics_for_assignee

        supabase = self.supabase or get_supabase()
        schedules = supabase.table("schedules").select("*").eq(
            "assignee", assignee
        ).neq("status", "cancelled").execute()

        return generate_ics_for_assignee(assignee, schedules.data or [])


# Singleton instance
_planner_agent: Optional[PlannerAgent] = None


async def get_planner_agent() -> PlannerAgent:
    """Get Planner Agent instance."""
    global _planner_agent
    if _planner_agent is None:
        _planner_agent = PlannerAgent()
    return _planner_agent