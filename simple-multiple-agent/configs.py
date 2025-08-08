from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Config(BaseSettings):
    CHAT_MODEL: str = "gpt-4o-mini"
    CODING_MODEL: str = "gpt-4o"
    SUPERVISOR_MODEL: str = "gpt-4o-mini"

    OPENAI_API_KEY: str
    TAVILY_API_KEY: str


settings = Config()
