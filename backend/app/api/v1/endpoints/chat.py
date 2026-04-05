from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.agent.graph import agent_graph
from app.services.integration.analytics import track_event
from app.services.session.cache import SessionCache
from app.utils.streaming import stream_text_chunks


router = APIRouter()
session_cache = SessionCache()


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    state = {
        "session_id": request.session_id,
        "user_id": request.user_id,
        "channel": request.channel,
        "input_text": request.message,
    }
    result = agent_graph.invoke(state)
    track_event(
        user_id=request.user_id,
        event_name="agent_chat_completed",
        properties={"channel": request.channel, "intent": result.get("intent", "unknown")},
    )
    session_cache.save_context(
        request.session_id,
        {"last_intent": result.get("intent"), "last_message": request.message},
    )
    return ChatResponse(
        session_id=request.session_id,
        response=result.get("final_reply", ""),
        source_docs=result.get("source_docs", []),
        compliance_passed=True,
    )


@router.post("/stream")
async def chat_stream(request: ChatRequest) -> StreamingResponse:
    state = {
        "session_id": request.session_id,
        "user_id": request.user_id,
        "channel": request.channel,
        "input_text": request.message,
    }
    result = agent_graph.invoke(state)
    text = result.get("final_reply", "")

    def event_stream():
        for chunk in stream_text_chunks(text):
            yield f"data: {chunk}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
