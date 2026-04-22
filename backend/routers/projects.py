"""Project API router."""

from typing import List
from uuid import UUID
from fastapi import APIRouter, HTTPException

from backend.models.schemas import ProjectCreate, ProjectUpdate, ProjectResponse
from backend.db.supabase import get_supabase

router = APIRouter()


@router.get("/", response_model=List[ProjectResponse])
async def list_projects(client_id: UUID | None = None, stage: int | None = None):
    """List all projects, optionally filtered by client or stage."""
    supabase = get_supabase()
    query = supabase.table("projects").select("*")
    if client_id:
        query = query.eq("client_id", str(client_id))
    if stage:
        query = query.eq("stage", stage)
    response = query.execute()
    return response.data


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(project_id: UUID):
    """Get a specific project by ID."""
    supabase = get_supabase()
    response = supabase.table("projects").select("*").eq("id", str(project_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Project not found")
    return response.data[0]


@router.post("/", response_model=ProjectResponse, status_code=201)
async def create_project(project: ProjectCreate):
    """Create a new project."""
    supabase = get_supabase()
    response = supabase.table("projects").insert(project.model_dump()).execute()
    if not response.data:
        raise HTTPException(status_code=500, detail="Failed to create project")
    return response.data[0]


@router.patch("/{project_id}", response_model=ProjectResponse)
async def update_project(project_id: UUID, project: ProjectUpdate):
    """Update a project."""
    supabase = get_supabase()
    update_data = project.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    response = supabase.table("projects").update(update_data).eq("id", str(project_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Project not found")
    return response.data[0]


@router.delete("/{project_id}", status_code=204)
async def delete_project(project_id: UUID):
    """Delete a project."""
    supabase = get_supabase()
    response = supabase.table("projects").delete().eq("id", str(project_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Project not found")