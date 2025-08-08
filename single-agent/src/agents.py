from configs import settings
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableSerializable
from langchain_openai import ChatOpenAI

from .prompts import SYSTEM_PROMPT
from .tools import search_tool


def create_agent() -> RunnableSerializable:
    llm = ChatOpenAI(model=settings.CHAT_MODEL, temperature=0)
    tools = [search_tool]
    tool_names = [tool.name for tool in tools]

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            MessagesPlaceholder(variable_name="messages"),
        ]
    )

    prompt = prompt.partial(tools=tool_names)

    agent = prompt | llm.bind_tools(tools)

    return agent
