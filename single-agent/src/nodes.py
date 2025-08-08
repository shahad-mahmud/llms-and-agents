from .agents import create_agent
from .schemas import State


def agent_node(state: State):
    agent = create_agent()

    response = agent.invoke({"messages": state["messages"]})

    return {"messages": [response]}
