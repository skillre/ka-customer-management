"""
KA Multi-Agent System - Backend API Entry Point
FastAPI application serving CRUD APIs and Webhook endpoints.
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from backend.routers import clients, contacts, projects, interactions, schedules
from backend.db.supabase import init_supabase


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifecycle management."""
    logger.info("Starting KA Multi-Agent System...")
    await init_supabase()
    yield
    logger.info("Shutting down KA Multi-Agent System...")


app = FastAPI(
    title="KA Multi-Agent System API",
    description="大客户经营多体智能协作系统 - 后端API服务",
    version="0.1.0",
    lifespan=lifespan,
)

# CORS configuration for Streamlit frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(clients.router, prefix="/api/clients", tags=["Clients"])
app.include_router(contacts.router, prefix="/api/contacts", tags=["Contacts"])
app.include_router(projects.router, prefix="/api/projects", tags=["Projects"])
app.include_router(interactions.router, prefix="/api/interactions", tags=["Interactions"])
app.include_router(schedules.router, prefix="/api/schedules", tags=["Schedules"])


@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "KA Multi-Agent System API is running"}


@app.get("/health")
async def health_check():
    """Detailed health check for container monitoring."""
    return {
        "status": "healthy",
        "version": "0.1.0",
    }