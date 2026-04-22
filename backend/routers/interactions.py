"""Interaction (日志/知识) API router."""

from typing import List
from uuid import UUID
from fastapi import APIRouter, HTTPException

from backend.models.schemas import InteractionCreate, InteractionUpdate, InteractionResponse
from backend.db.supabase import get_supabase

router = APIRouter()


@router.get("/", response_model=List[InteractionResponse])
async def list_interactions(project_id: UUID | None = None):
    """List all interactions, optionally filtered by project."""
    supabase = get_supabase()
    query = supabase.table("interactions").select("*")
    if project_id:
        query = query.eq("project_id", str(project_id))
    response = query.execute()
    return response.data


@router.get("/{interaction_id}", response_model=InteractionResponse)
async def get_interaction(interaction_id: UUID):
    """Get a specific interaction by ID."""
    supabase = get_supabase()
    response = supabase.table("interactions").select("*").eq("id", str(interaction_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return response.data[0]


@router.post("/", response_model=InteractionResponse, status_code=201)
async def create_interaction(interaction: InteractionCreate):
    """Create a new interaction (used by Agent for invisible entry)."""
    supabase = get_supabase()
    response = supabase.table("interactions").insert(interaction.model_dump()).execute()
    if not response.data:
        raise HTTPException(status_code=500, detail="Failed to create interaction")
    return response.data[0]


@router.patch("/{interaction_id}", response_model=InteractionResponse)
async def update_interaction(interaction_id: UUID, interaction: InteractionUpdate):
    """Update an interaction."""
    supabase = get_supabase()
    update_data = interaction.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    response = supabase.table("interactions").update(update_data).eq("id", str(interaction_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return response.data[0]


@router.delete("/{interaction_id}", status_code=204)
async def delete_interaction(interaction_id: UUID):
    """Delete an interaction."""
    supabase = get_supabase()
    response = supabase.table("interactions").delete().eq("id", str(interaction_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Interaction not found")