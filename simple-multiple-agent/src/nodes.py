from langgraph.prebuilt import ToolNode

from .agents import create_agent, create_gmail_agent, create_supervisor_agent
from .schemas import State
from .tools import gamil_tools, search_tool


def agent_node(state: State):
    agent = create_agent()

    response = agent.invoke({"messages": state["messages"]})

    return {"messages": [response]}


def gmail_agent_node(state: State):
    agent = create_gmail_agent()

    response = agent.invoke({"messages": state["messages"]})

    return {"messages": [response]}


def supervisor_node(state: State):
    agent = create_supervisor_agent()

    response = agent.invoke({"messages": state["messages"]})

    return {"next_agent": response.agent}


tool_node = ToolNode(tools=[search_tool])
gmail_tool_node = ToolNode(tools=gamil_tools)
