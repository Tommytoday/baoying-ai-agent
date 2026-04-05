from fastapi import APIRouter
from pydantic import BaseModel


router = APIRouter()


class HandoffRequest(BaseModel):
    session_id: str
    user_id: str
    reason: str


@router.post("/human")
async def handoff_to_human(payload: HandoffRequest) -> dict:
    return {
        "session_id": payload.session_id,
        "user_id": payload.user_id,
        "status": "queued",
        "reason": payload.reason,
        "message": "已为您提交人工服务请求，请稍候。",
    }
