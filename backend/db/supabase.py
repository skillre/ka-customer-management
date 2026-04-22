"""
Supabase database connection and initialization.
"""

from typing import Optional
from supabase import create_client, Client
from pydantic_settings import BaseSettings
from loguru import logger

from shared.config import settings


_client: Optional[Client] = None


async def init_supabase() -> Client:
    """Initialize Supabase client connection."""
    global _client
    if _client is None:
        _client = create_client(
            settings.SUPABASE_URL,
            settings.SUPABASE_SERVICE_KEY,  # Use service key for backend operations
        )
        logger.info(f"Supabase client initialized: {settings.SUPABASE_URL}")
    return _client


def get_supabase() -> Client:
    """Get the Supabase client instance."""
    if _client is None:
        raise RuntimeError("Supabase client not initialized. Call init_supabase() first.")
    return _client