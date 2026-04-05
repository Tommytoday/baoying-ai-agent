from langgraph.graph import END, StateGraph

from app.services.agent.nodes import compliance_node, generate_node, intent_node, retrieve_node
from app.services.agent.state import AgentState


def build_agent_graph():
    workflow = StateGraph(AgentState)
    workflow.add_node("intent", intent_node)
    workflow.add_node("retrieve", retrieve_node)
    workflow.add_node("generate", generate_node)
    workflow.add_node("compliance", compliance_node)

    workflow.set_entry_point("intent")
    workflow.add_edge("intent", "retrieve")
    workflow.add_edge("retrieve", "generate")
    workflow.add_edge("generate", "compliance")
    workflow.add_edge("compliance", END)
    return workflow.compile()


agent_graph = build_agent_graph()
