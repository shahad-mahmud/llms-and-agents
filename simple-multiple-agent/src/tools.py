from dotenv import load_dotenv
from langchain_google_community import GmailToolkit
from langchain_tavily import TavilySearch

load_dotenv()

# to use tavily search, we need to get the API key from: https://app.tavily.com/home
# and set it in the .env file

search_tool = TavilySearch(max_results=5, topic="general")


# details on how to use gmail tools: https://python.langchain.com/docs/integrations/tools/gmail/
_toolkit = GmailToolkit()
gamil_tools = _toolkit.get_tools()
