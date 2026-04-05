from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    session_id: str = Field(..., description="User session id")
    user_id: str = Field(..., description="Business user id")
    message: str = Field(..., description="User message")
    channel: str = Field(default="web", description="miniapp/web/app")
    with_voice: bool = Field(default=False)
    with_image: bool = Field(default=False)


class ChatResponse(BaseModel):
    session_id: str
    response: str
    source_docs: list[str] = []
    compliance_passed: bool = True
