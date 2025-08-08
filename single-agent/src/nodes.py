from langgraph.prebuilt import ToolNode

from .agents import create_agent
from .schemas import State
from .tools import search_tool


def agent_node(state: State):
    agent = create_agent()

    response = agent.invoke({"messages": state["messages"]})

    return {"messages": [response]}


tool_node = ToolNode(tools=[search_tool])
