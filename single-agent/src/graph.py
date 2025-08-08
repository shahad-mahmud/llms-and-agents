from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from .nodes import agent_node, tool_node
from .schemas import State


def router(state: State):
    last_message = state["messages"][-1]

    if last_message.tool_calls and len(last_message.tool_calls) > 0:
        return "tool"
    else:
        return END


def create_graph():
    graph = StateGraph(State)

    graph.add_node("agent", agent_node)
    graph.add_node("tool", tool_node)

    graph.add_edge(START, "agent")

    graph.add_conditional_edges("agent", router, {"tool": "tool", END: END})
    graph.add_edge("tool", "agent")

    checkpointer = InMemorySaver()
    compiled_graph = graph.compile(checkpointer=checkpointer)

    return compiled_graph
