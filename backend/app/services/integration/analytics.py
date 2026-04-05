from app.core.config import settings


def track_event(user_id: str, event_name: str, properties: dict | None = None) -> None:
    if not settings.analytics_enable:
        return
    payload = {
        "project": settings.sensors_project,
        "user_id": user_id,
        "event_name": event_name,
        "properties": properties or {},
    }
    # Placeholder for Sensors Analytics SDK call.
    print(f"[analytics] {payload}")
