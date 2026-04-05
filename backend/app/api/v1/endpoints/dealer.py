from fastapi import APIRouter
from pydantic import BaseModel


router = APIRouter()


class DealerDigestRequest(BaseModel):
    dealer_id: str


@router.post("/weekly-digest")
async def dealer_weekly_digest(payload: DealerDigestRequest) -> dict:
    return {
        "dealer_id": payload.dealer_id,
        "digest": {
            "follow_up_count": 12,
            "subscription_conversion": "17.5%",
            "hot_topics": ["轻赢99", "妈妈加油组合", "自动订货"],
        },
    }
