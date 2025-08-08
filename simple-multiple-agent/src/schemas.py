from operator import add
from typing import Annotated, Literal, TypedDict

from langchain_core.messages import BaseMessage
from pydantic import BaseModel


class State(TypedDict):
    messages: Annotated[list[BaseMessage], add]
    next_agent: str = "agent"


class NextAgent(BaseModel):
    agent: Literal["agent", "gmail_agent"]
