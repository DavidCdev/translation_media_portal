from fastapi import APIRouter, Request
from datetime import datetime
from app.services.analytics import summary

router = APIRouter()


@router.get("/summary")
async def get_summary(request: Request, since: str | None = None):
    db = request.app.state.db
    parsed = None
    if since:
        parsed = datetime.fromisoformat(since)
    return summary(db, parsed)

