from typing import Any


class OrderService:
    """Reserved API adapter for OMS/CRM integration."""

    async def query_order(self, user_id: str, order_id: str) -> dict[str, Any]:
        return {"user_id": user_id, "order_id": order_id, "status": "mocked_pending"}

    async def update_subscription(self, user_id: str, plan_code: str, action: str) -> dict[str, Any]:
        return {
            "user_id": user_id,
            "plan_code": plan_code,
            "action": action,
            "result": "mocked_success",
        }
