"""Pydantic models for API request/response validation."""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from uuid import UUID


# ============ Client Models ============

class ClientBase(BaseModel):
    """Base model for client data."""
    name: str = Field(..., min_length=1, max_length=200)
    industry: Optional[str] = None
    region: Optional[str] = None
    tags: Dict[str, Any] = Field(default_factory=dict)


class ClientCreate(ClientBase):
    """Model for creating a new client."""
    pass


class ClientUpdate(BaseModel):
    """Model for updating client data."""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    industry: Optional[str] = None
    region: Optional[str] = None
    tags: Optional[Dict[str, Any]] = None


class ClientResponse(ClientBase):
    """Model for client API response."""
    id: UUID
    created_at: datetime
    updated_at: datetime


# ============ Contact Models ============

class ContactBase(BaseModel):
    """Base model for contact (干系人) data."""
    name: str = Field(..., min_length=1, max_length=100)
    title: Optional[str] = None
    department: Optional[str] = None
    tech_preference: Optional[str] = None
    bus_preference: Optional[str] = None
    reports_to: Optional[UUID] = None
    influence_level: int = Field(default=3, ge=1, le=5)


class ContactCreate(ContactBase):
    """Model for creating a new contact."""
    client_id: UUID


class ContactUpdate(BaseModel):
    """Model for updating contact data."""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    title: Optional[str] = None
    department: Optional[str] = None
    tech_preference: Optional[str] = None
    bus_preference: Optional[str] = None
    reports_to: Optional[UUID] = None
    influence_level: Optional[int] = Field(None, ge=1, le=5)


class ContactResponse(ContactBase):
    """Model for contact API response."""
    id: UUID
    client_id: UUID
    created_at: datetime
    updated_at: datetime


# ============ Project Models ============

class ProjectStage(int):
    """Project stage enumeration (1-7)."""
    LEAD = 1
    OPPORTUNITY = 2
    POC = 3
    INITIATION = 4
    BIDDING = 5
    DELIVERY = 6
    MAINTENANCE = 7


class ProjectBase(BaseModel):
    """Base model for project data."""
    name: str = Field(..., min_length=1, max_length=200)
    stage: int = Field(default=1, ge=1, le=7)
    expected_value: Optional[float] = None
    health_rating: Optional[str] = Field(None, pattern="^(green|yellow|red)$")
    owner: Optional[str] = None


class ProjectCreate(ProjectBase):
    """Model for creating a new project."""
    client_id: UUID


class ProjectUpdate(BaseModel):
    """Model for updating project data."""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    stage: Optional[int] = Field(None, ge=1, le=7)
    expected_value: Optional[float] = None
    health_rating: Optional[str] = Field(None, pattern="^(green|yellow|red)$")
    owner: Optional[str] = None


class ProjectResponse(ProjectBase):
    """Model for project API response."""
    id: UUID
    client_id: UUID
    created_at: datetime
    updated_at: datetime


# ============ Interaction Models ============

class InteractionType(str):
    """Interaction type enumeration."""
    MEETING = "meeting"
    EMAIL = "email"
    CALL = "call"
    DOCUMENT = "document"
    NOTE = "note"


class InteractionBase(BaseModel):
    """Base model for interaction (日志/知识) data."""
    type: str = Field(..., pattern="^(meeting|email|call|document|note)$")
    raw_text: Optional[str] = None
    structured_data: Dict[str, Any] = Field(default_factory=dict)


class InteractionCreate(InteractionBase):
    """Model for creating a new interaction."""
    project_id: UUID
    contact_id: Optional[UUID] = None


class InteractionUpdate(BaseModel):
    """Model for updating interaction data."""
    type: Optional[str] = Field(None, pattern="^(meeting|email|call|document|note)$")
    raw_text: Optional[str] = None
    structured_data: Optional[Dict[str, Any]] = None
    contact_id: Optional[UUID] = None


class InteractionResponse(InteractionBase):
    """Model for interaction API response."""
    id: UUID
    project_id: UUID
    contact_id: Optional[UUID] = None
    created_at: datetime


# ============ Schedule Models ============

class ScheduleStatus(str):
    """Schedule status enumeration."""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class ScheduleBase(BaseModel):
    """Base model for schedule data."""
    assignee: str = Field(..., min_length=1, max_length=100)
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    start_time: datetime
    end_time: datetime
    status: str = Field(default="pending", pattern="^(pending|in_progress|completed|cancelled)$")


class ScheduleCreate(ScheduleBase):
    """Model for creating a new schedule."""
    project_id: UUID


class ScheduleUpdate(BaseModel):
    """Model for updating schedule data."""
    assignee: Optional[str] = Field(None, min_length=1, max_length=100)
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    status: Optional[str] = Field(None, pattern="^(pending|in_progress|completed|cancelled)$")


class ScheduleResponse(ScheduleBase):
    """Model for schedule API response."""
    id: UUID
    project_id: UUID
    ics_uid: Optional[str] = None
    created_at: datetime
    updated_at: datetime