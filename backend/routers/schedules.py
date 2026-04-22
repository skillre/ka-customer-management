"""Schedule API router with iCal generation."""

from typing import List
from uuid import UUID
from datetime import datetime
from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from backend.models.schemas import ScheduleCreate, ScheduleUpdate, ScheduleResponse
from backend.db.supabase import get_supabase
from backend.services.icalendar import generate_icalendar, generate_ics_for_assignee

router = APIRouter()


@router.get("/", response_model=List[ScheduleResponse])
async def list_schedules(project_id: UUID | None = None, assignee: str | None = None):
    """List all schedules, optionally filtered by project or assignee."""
    supabase = get_supabase()
    query = supabase.table("schedules").select("*")
    if project_id:
        query = query.eq("project_id", str(project_id))
    if assignee:
        query = query.eq("assignee", assignee)
    response = query.execute()
    return response.data


@router.get("/{schedule_id}", response_model=ScheduleResponse)
async def get_schedule(schedule_id: UUID):
    """Get a specific schedule by ID."""
    supabase = get_supabase()
    response = supabase.table("schedules").select("*").eq("id", str(schedule_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Schedule not found")
    return response.data[0]


@router.post("/", response_model=ScheduleResponse, status_code=201)
async def create_schedule(schedule: ScheduleCreate):
    """Create a new schedule."""
    supabase = get_supabase()
    data = schedule.model_dump()
    data["ics_uid"] = f"ka-{schedule.project_id}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
    response = supabase.table("schedules").insert(data).execute()
    if not response.data:
        raise HTTPException(status_code=500, detail="Failed to create schedule")
    return response.data[0]


@router.patch("/{schedule_id}", response_model=ScheduleResponse)
async def update_schedule(schedule_id: UUID, schedule: ScheduleUpdate):
    """Update a schedule."""
    supabase = get_supabase()
    update_data = schedule.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    response = supabase.table("schedules").update(update_data).eq("id", str(schedule_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Schedule not found")
    return response.data[0]


@router.delete("/{schedule_id}", status_code=204)
async def delete_schedule(schedule_id: UUID):
    """Delete a schedule."""
    supabase = get_supabase()
    response = supabase.table("schedules").delete().eq("id", str(schedule_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Schedule not found")


# ============ iCal Subscription Endpoints ============

@router.get("/ical/{assignee}")
async def get_ical_feed(assignee: str):
    """Get iCal subscription feed for a specific assignee."""
    supabase = get_supabase()
    response = supabase.table("schedules").select("*").eq("assignee", assignee).execute()
    ics_content = generate_ics_for_assignee(assignee, response.data)
    return Response(
        content=ics_content,
        media_type="text/calendar",
        headers={"Content-Disposition": f"attachment; filename={assignee}-schedule.ics"}
    )