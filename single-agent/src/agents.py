from configs import settings
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableSerializable
from langchain_openai import ChatOpenAI

from .prompts import SYSTEM_PROMPT


def create_agent() -> RunnableSerializable:
    llm = ChatOpenAI(model=settings.CHAT_MODEL, temperature=0)

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            MessagesPlaceholder(variable_name="messages"),
        ]
    )

    agent = prompt | llm

    return agent
