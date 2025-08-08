from configs import settings
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableSerializable
from langchain_openai import ChatOpenAI

from .prompts import GMAIL_PROMPT, SUPERVISOR_PROMPT, SYSTEM_PROMPT
from .schemas import NextAgent
from .tools import gamil_tools, search_tool


def create_agent() -> RunnableSerializable:
    llm = ChatOpenAI(model=settings.CHAT_MODEL, temperature=0.3)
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


def create_gmail_agent() -> RunnableSerializable:
    llm = ChatOpenAI(model=settings.CODING_MODEL, temperature=0.2)
    tools = gamil_tools
    tool_names = [tool.name for tool in tools]

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", GMAIL_PROMPT),
            MessagesPlaceholder(variable_name="messages"),
        ]
    )

    prompt = prompt.partial(tools=tool_names)

    agent = prompt | llm.bind_tools(tools)

    return agent


def create_supervisor_agent() -> RunnableSerializable:
    llm = ChatOpenAI(model=settings.SUPERVISOR_MODEL, temperature=0)

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SUPERVISOR_PROMPT),
        ]
    )

    agent = prompt | llm.with_structured_output(NextAgent)

    return agent
