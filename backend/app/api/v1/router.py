from fastapi import APIRouter

from app.api.v1.endpoints.chat import router as chat_router
from app.api.v1.endpoints.dealer import router as dealer_router
from app.api.v1.endpoints.handoff import router as handoff_router
from app.api.v1.endpoints.orders import router as orders_router


api_router = APIRouter()
api_router.include_router(chat_router, prefix="/chat", tags=["chat"])
api_router.include_router(orders_router, prefix="/orders", tags=["orders"])
api_router.include_router(handoff_router, prefix="/handoff", tags=["handoff"])
api_router.include_router(dealer_router, prefix="/dealer", tags=["dealer"])
