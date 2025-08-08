from langchain_tavily import TavilySearch

# to use tavily search, we need to get the API key from: https://app.tavily.com/home
# and set it in the .env file

search_tool = TavilySearch(max_results=5, topic="general")
