from fastapi import APIRouter
from pydantic import BaseModel

from app.services.integration.order_api import OrderService


router = APIRouter()
order_service = OrderService()


class OrderQueryRequest(BaseModel):
    user_id: str
    order_id: str


class SubscriptionUpdateRequest(BaseModel):
    user_id: str
    plan_code: str
    action: str


@router.post("/query")
async def query_order(payload: OrderQueryRequest) -> dict:
    return await order_service.query_order(payload.user_id, payload.order_id)


@router.post("/subscription")
async def update_subscription(payload: SubscriptionUpdateRequest) -> dict:
    return await order_service.update_subscription(payload.user_id, payload.plan_code, payload.action)
