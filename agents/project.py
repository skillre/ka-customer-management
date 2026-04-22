"""
Project Agent - 7阶段项目生命周期控制塔
管理项目状态流转、阶段跃迁判定、风险预警。
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass
from enum import IntEnum
from loguru import logger

from shared.utils.llm import LLMProvider, get_llm
from backend.db.supabase import get_supabase


class ProjectStage(IntEnum):
    """项目阶段枚举."""
    LEAD = 1      # 线索
    OPPORTUNITY = 2  # 商机
    POC = 3       # 技术验证
    INITIATION = 4   # 立项
    BIDDING = 5   # 招投标
    DELIVERY = 6  # 交付
    MAINTENANCE = 7  # 维护


STAGE_NAMES = {
    1: "线索 (Lead)",
    2: "商机 (Opportunity)",
    3: "POC (技术验证)",
    4: "立项 (Initiation)",
    5: "招投标 (Bidding)",
    6: "交付 (Delivery)",
    7: "维护 (Maintenance)",
}

STAGE_TRANSITION_CRITERIA = {
    1: "确认客户有初步意向，建立商机卡片",
    2: "完成初步需求沟通，确认技术可行性",
    3: "POC测试通过，客户认可技术方案",
    4: "客户内部立项流程启动",
    5: "进入正式招投标阶段",
    6: "中标，启动交付实施",
    7: "交付验收完成，进入维护期",
}


@dataclass
class StageAssessment:
    """阶段评估结果."""
    current_stage: int
    suggested_stage: Optional[int] = None
    can_advance: bool = False
    blockers: List[str] = []
    recommendations: List[str] = []
    health_status: str = "green"


PROJECT_SYSTEM_PROMPT = """你是一个项目生命周期管理专家。分析项目状态，判定阶段跃迁条件是否满足。

## 7阶段流水线:
1. 线索 (Lead): Intelligence捕获异动，建立待甄别卡片
2. 商机 (Opportunity): CRM启动干系人图谱绘制
3. POC (技术验证): 高频交互期，追踪测试指标
4. 立项 (Initiation): 推动客户侧流程
5. 招投标 (Bidding): 冲刺期，拆解标书工序
6. 交付 (Delivery): 跟进分期建设节点
7. 维护 (Maintenance): 低频监控期，孵化商机

## 阶段跃迁条件:
- 线索→商机: 确认客户有初步意向
- 商机→POC: 完成初步需求沟通，确认技术可行性
- POC→立项: POC测试通过，客户认可方案
- 立项→招投标: 客户内部立项流程启动
- 招投标→交付: 中标，启动实施
- 交付→维护: 交付验收完成

## 输出格式 (JSON):
{
  "current_stage": 当前阶段数字,
  "suggested_stage": 建议阶段数字 (如有跃迁),
  "can_advance": 是否可以推进,
  "blockers": ["阻碍因素列表"],
  "recommendations": ["建议行动列表"],
  "health_status": "green/yellow/red",
  "analysis": "详细分析说明"
}
"""


class ProjectAgent:
    """Project Agent: 项目生命周期控制."""

    def __init__(self, llm: Optional[LLMProvider] = None):
        self.llm = llm
        self.supabase = None

    async def assess_stage(
        self,
        project_id: str,
        context: Optional[str] = None,
    ) -> StageAssessment:
        """评估项目当前阶段状态."""
        supabase = self.supabase or get_supabase()

        # 获取项目信息
        project = supabase.table("projects").select("*").eq(
            "id", project_id
        ).execute()

        if not project.data:
            raise ValueError(f"Project not found: {project_id}")

        project_data = project.data[0]
        current_stage = project_data.get("stage", 1)

        # 获取项目的交互记录作为上下文
        interactions = supabase.table("interactions").select("*").eq(
            "project_id", project_id
        ).order("created_at", desc=True).limit(10).execute()

        interaction_context = ""
        if interactions.data:
            interaction_context = "\n".join([
                f"- [{i.get('type')}] {i.get('raw_text', '')[:200]}"
                for i in interactions.data[:5]
            ])

        # 调用LLM评估
        llm = self.llm or await get_llm()

        prompt = f"""分析以下项目状态，评估阶段跃迁条件:

项目名称: {project_data.get('name')}
当前阶段: {STAGE_NAMES.get(current_stage)}
预期价值: {project_data.get('expected_value')}

最近交互记录:
{interaction_context}

额外上下文:
{context or '无'}

请评估当前阶段状态，判断是否可以推进到下一阶段。"""

        try:
            result = await llm.generate_json(
                prompt=prompt,
                system_prompt=PROJECT_SYSTEM_PROMPT,
                temperature=0.3,
            )

            return StageAssessment(
                current_stage=result.get("current_stage", current_stage),
                suggested_stage=result.get("suggested_stage"),
                can_advance=result.get("can_advance", False),
                blockers=result.get("blockers", []),
                recommendations=result.get("recommendations", []),
                health_status=result.get("health_status", "green"),
            )
        except Exception as e:
            logger.error(f"Stage assessment failed: {e}")
            # 降级处理
            return StageAssessment(
                current_stage=current_stage,
                health_status=project_data.get("health_rating", "green"),
            )

    async def advance_stage(
        self,
        project_id: str,
        new_stage: int,
        reason: str,
    ) -> Dict[str, Any]:
        """推进项目阶段."""
        supabase = self.supabase or get_supabase()

        if new_stage < 1 or new_stage > 7:
            raise ValueError("Stage must be between 1 and 7")

        # 更新数据库
        result = supabase.table("projects").update({
            "stage": new_stage,
            "updated_at": "NOW()",
        }).eq("id", project_id).execute()

        if result.data:
            logger.info(f"Project {project_id} advanced to stage {new_stage}: {reason}")
            return {
                "success": True,
                "project_id": project_id,
                "new_stage": new_stage,
                "stage_name": STAGE_NAMES.get(new_stage),
                "reason": reason,
            }
        else:
            return {"success": False, "error": "Update failed"}

    async def check_health(
        self,
        project_id: str,
    ) -> Dict[str, Any]:
        """检查项目健康状态."""
        supabase = self.supabase or get_supabase()

        project = supabase.table("projects").select("*").eq(
            "id", project_id
        ).execute()

        if not project.data:
            return {"error": "Project not found"}

        project_data = project.data[0]

        # 获取待办任务
        schedules = supabase.table("schedules").select("*").eq(
            "project_id", project_id
        ).eq("status", "pending").execute()

        pending_count = len(schedules.data) if schedules.data else 0

        # 基本健康判断
        health = project_data.get("health_rating", "green")

        # 如果有大量待办或长期无交互，降级健康状态
        interactions = supabase.table("interactions").select("created_at").eq(
            "project_id", project_id
        ).order("created_at", desc=True).limit(1).execute()

        last_interaction_days = None
        if interactions.data:
            from datetime import datetime
            last = datetime.fromisoformat(interactions.data[0]["created_at"].replace("Z", "+00:00"))
            days_since = (datetime.now() - last.replace(tzinfo=None)).days
            last_interaction_days = days_since

            if days_since > 14:
                health = "yellow" if health == "green" else health
            if days_since > 30:
                health = "red"

        if pending_count > 5:
            health = "yellow" if health == "green" else health

        return {
            "project_id": project_id,
            "health_status": health,
            "pending_tasks": pending_count,
            "last_interaction_days": last_interaction_days,
            "stage": project_data.get("stage"),
        }

    async def get_pipeline_summary(self) -> Dict[str, Any]:
        """获取项目流水线总览."""
        supabase = self.supabase or get_supabase()

        # 按阶段统计项目
        response = supabase.rpc("get_project_stage_summary").execute()

        if not response.data:
            # 手动统计
            projects = supabase.table("projects").select("stage, expected_value").execute()
            summary = {}
            for p in (projects.data or []):
                stage = p.get("stage", 1)
                if stage not in summary:
                    summary[stage] = {"count": 0, "total_value": 0}
                summary[stage]["count"] += 1
                summary[stage]["total_value"] += float(p.get("expected_value") or 0)
            return {"summary": summary, "stage_names": STAGE_NAMES}

        return {"summary": response.data, "stage_names": STAGE_NAMES}


# Singleton instance
_project_agent: Optional[ProjectAgent] = None


async def get_project_agent() -> ProjectAgent:
    """Get Project Agent instance."""
    global _project_agent
    if _project_agent is None:
        _project_agent = ProjectAgent()
    return _project_agent