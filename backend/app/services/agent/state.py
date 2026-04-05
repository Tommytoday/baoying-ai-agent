from typing import TypedDict


class AgentState(TypedDict, total=False):
    session_id: str
    user_id: str
    channel: str
    input_text: str
    intent: str
    context_docs: list[str]
    draft_reply: str
    final_reply: str
    source_docs: list[str]
