from dotenv import load_dotenv
from langchain_core.tools import Tool, tool
import os
from langchain_community.utilities.tavily_search import TavilySearchAPIWrapper

load_dotenv()  # Load environment variables from a .env file if present

os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")
        
def search_tool():
    """Return structured search results including URLs."""
    
    search = TavilySearchAPIWrapper()
    
    return Tool(
        name="tavily_search",
        func=search.raw_results,
        description="Useful for when you need to answer questions about current events or find specific information from the web. Input should be a search query."
    )
    
    
