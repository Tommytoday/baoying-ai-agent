from app.prompts.system import BASE_SYSTEM_PROMPT, RAG_ANSWER_TEMPLATE
from app.services.agent.state import AgentState
from app.services.compliance.guardrails import apply_compliance
from app.services.llm.client import invoke_llm
from app.services.rag.retriever import search_knowledge


def intent_node(state: AgentState) -> AgentState:
    text = state.get("input_text", "")
    if any(word in text for word in ["订单", "订阅", "发货"]):
        state["intent"] = "business_service"
    elif any(word in text for word in ["情绪", "焦虑", "压力"]):
        state["intent"] = "emotional_support"
    else:
        state["intent"] = "health_consult"
    return state


def retrieve_node(state: AgentState) -> AgentState:
    query = state.get("input_text", "")
    docs = search_knowledge(query=query, top_k=4)
    state["context_docs"] = docs
    state["source_docs"] = docs
    return state


def generate_node(state: AgentState) -> AgentState:
    query = state.get("input_text", "")
    context = "\n".join(state.get("context_docs", [])) or "暂无可用知识。"
    prompt = RAG_ANSWER_TEMPLATE.format(query=query, context=context)
    response = invoke_llm(BASE_SYSTEM_PROMPT, prompt)
    state["draft_reply"] = response
    return state


def compliance_node(state: AgentState) -> AgentState:
    draft = state.get("draft_reply", "暂时无法回答，请稍后再试。")
    state["final_reply"] = apply_compliance(draft)
    return state
