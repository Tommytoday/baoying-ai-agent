from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from app.core.config import settings


def get_chat_model(streaming: bool = False) -> ChatOpenAI:
    return ChatOpenAI(
        model=settings.llm_model,
        api_key=settings.llm_api_key,
        base_url=settings.llm_base_url or None,
        temperature=0.3,
        streaming=streaming,
    )


def invoke_llm(system_prompt: str, user_prompt: str) -> str:
    model = get_chat_model(streaming=False)
    result = model.invoke(
        [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ]
    )
    return result.content if isinstance(result.content, str) else str(result.content)
