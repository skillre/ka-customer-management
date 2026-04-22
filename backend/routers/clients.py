"""Client API router."""

from typing import List
from uuid import UUID
from fastapi import APIRouter, HTTPException, Depends

from backend.models.schemas import ClientCreate, ClientUpdate, ClientResponse
from backend.db.supabase import get_supabase

router = APIRouter()


@router.get("/", response_model=List[ClientResponse])
async def list_clients():
    """List all clients."""
    supabase = get_supabase()
    response = supabase.table("clients").select("*").execute()
    return response.data


@router.get("/{client_id}", response_model=ClientResponse)
async def get_client(client_id: UUID):
    """Get a specific client by ID."""
    supabase = get_supabase()
    response = supabase.table("clients").select("*").eq("id", str(client_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Client not found")
    return response.data[0]


@router.post("/", response_model=ClientResponse, status_code=201)
async def create_client(client: ClientCreate):
    """Create a new client."""
    supabase = get_supabase()
    response = supabase.table("clients").insert(client.model_dump()).execute()
    if not response.data:
        raise HTTPException(status_code=500, detail="Failed to create client")
    return response.data[0]


@router.patch("/{client_id}", response_model=ClientResponse)
async def update_client(client_id: UUID, client: ClientUpdate):
    """Update a client."""
    supabase = get_supabase()
    update_data = client.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    response = supabase.table("clients").update(update_data).eq("id", str(client_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Client not found")
    return response.data[0]


@router.delete("/{client_id}", status_code=204)
async def delete_client(client_id: UUID):
    """Delete a client."""
    supabase = get_supabase()
    response = supabase.table("clients").delete().eq("id", str(client_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Client not found")