import logging

from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db

logger = logging.getLogger(__name__)

router = APIRouter()


class PingResponse(BaseModel):
    """Ping response schema"""

    status: str
    message: str


@router.get(
    "/ping",
    response_model=PingResponse,
    tags=["health"],
    summary="Health check endpoint",
)
async def pong(
    response: Response,
    session: AsyncSession = Depends(get_db),
):
    """
    Health check endpoint to verify API and database connectivity.

    Returns the current status of the API and database connection.
    """
    try:
        # Verify database connection by executing a simple query
        await session.execute(text("SELECT 1"))
        db_status = "connected"
    except Exception:
        logger.exception("Database health check failed")
        db_status = "disconnected"

    if db_status == "disconnected":
        response.status_code = 503
        return PingResponse(
            status="degraded",
            message="API is running but database connection is unavailable",
        )

    return PingResponse(status="healthy", message="API and database are operational")
