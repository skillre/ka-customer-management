"""Contact (干系人) API router."""

from typing import List
from uuid import UUID
from fastapi import APIRouter, HTTPException

from backend.models.schemas import ContactCreate, ContactUpdate, ContactResponse
from backend.db.supabase import get_supabase

router = APIRouter()


@router.get("/", response_model=List[ContactResponse])
async def list_contacts(client_id: UUID | None = None):
    """List all contacts, optionally filtered by client."""
    supabase = get_supabase()
    query = supabase.table("contacts").select("*")
    if client_id:
        query = query.eq("client_id", str(client_id))
    response = query.execute()
    return response.data


@router.get("/{contact_id}", response_model=ContactResponse)
async def get_contact(contact_id: UUID):
    """Get a specific contact by ID."""
    supabase = get_supabase()
    response = supabase.table("contacts").select("*").eq("id", str(contact_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Contact not found")
    return response.data[0]


@router.post("/", response_model=ContactResponse, status_code=201)
async def create_contact(contact: ContactCreate):
    """Create a new contact."""
    supabase = get_supabase()
    response = supabase.table("contacts").insert(contact.model_dump()).execute()
    if not response.data:
        raise HTTPException(status_code=500, detail="Failed to create contact")
    return response.data[0]


@router.patch("/{contact_id}", response_model=ContactResponse)
async def update_contact(contact_id: UUID, contact: ContactUpdate):
    """Update a contact."""
    supabase = get_supabase()
    update_data = contact.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields to update")
    response = supabase.table("contacts").update(update_data).eq("id", str(contact_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Contact not found")
    return response.data[0]


@router.delete("/{contact_id}", status_code=204)
async def delete_contact(contact_id: UUID):
    """Delete a contact."""
    supabase = get_supabase()
    response = supabase.table("contacts").delete().eq("id", str(contact_id)).execute()
    if not response.data:
        raise HTTPException(status_code=404, detail="Contact not found")