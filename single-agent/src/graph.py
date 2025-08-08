from langgraph.graph import END, START, StateGraph

from .nodes import agent_node
from .schemas import State


def create_graph():
    graph = StateGraph(State)

    graph.add_node("agent", agent_node)

    graph.add_edge(START, "agent")
    graph.add_edge("agent", END)

    compiled_graph = graph.compile()

    return compiled_graph
