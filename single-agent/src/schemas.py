from operator import add
from typing import Annotated, TypedDict

from langchain_core.messages import BaseMessage


class State(TypedDict):
    messages: Annotated[list[BaseMessage], add]
