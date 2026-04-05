import json

import redis

from app.core.config import settings


class SessionCache:
    def __init__(self) -> None:
        self.client = redis.Redis.from_url(settings.redis_url, decode_responses=True)

    def save_context(self, session_id: str, data: dict) -> None:
        self.client.setex(f"session:{session_id}", 60 * 60 * 24, json.dumps(data, ensure_ascii=False))

    def load_context(self, session_id: str) -> dict:
        raw = self.client.get(f"session:{session_id}")
        return json.loads(raw) if raw else {}
