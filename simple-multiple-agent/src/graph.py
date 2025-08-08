from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from .nodes import (
    agent_node,
    gmail_agent_node,
    gmail_tool_node,
    supervisor_node,
    tool_node,
)
from .schemas import State


def router(state: State):
    last_message = state["messages"][-1]

    if last_message.tool_calls and len(last_message.tool_calls) > 0:
        return "tool"
    else:
        return END


def gmail_router(state: State):
    last_message = state["messages"][-1]

    if last_message.tool_calls and len(last_message.tool_calls) > 0:
        return "gmail_tool"
    else:
        return END


def supervisor_router(state: State):
    return state["next_agent"]


def create_graph():
    graph = StateGraph(State)

    graph.add_node("agent", agent_node)
    graph.add_node("gmail_agent", gmail_agent_node)
    graph.add_node("tool", tool_node)
    graph.add_node("gmail_tool", gmail_tool_node)
    graph.add_node("supervisor", supervisor_node)

    graph.add_edge(START, "supervisor")

    graph.add_conditional_edges(
        "supervisor",
        supervisor_router,
        {"agent": "agent", "gmail_agent": "gmail_agent"},
    )
    graph.add_conditional_edges("agent", router, {"tool": "tool", END: END})
    graph.add_conditional_edges(
        "gmail_agent", gmail_router, {"gmail_tool": "gmail_tool", END: END}
    )
    graph.add_edge("tool", "agent")
    graph.add_edge("gmail_tool", "gmail_agent")

    checkpointer = InMemorySaver()
    compiled_graph = graph.compile(checkpointer=checkpointer)

    return compiled_graph
