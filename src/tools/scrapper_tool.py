from langchain_core.tools import Tool, tool
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import requests

load_dotenv()  # Load environment variables from a .env file if present

def scrapper_tool():
    """Scrape and extract text content from a given URL."""
    
    def scrape(url: str) -> str:
        response = requests.get(url)
        if response.status_code != 200:
            return f"Failed to retrieve content. Status code: {response.status_code}"

        soup = BeautifulSoup(response.content, 'html.parser')
        texts = soup.stripped_strings
        return ' '.join(texts)

    scrapper_tool = Tool(
        name="web_scraper",
        func=scrape,
        description="""Use this tool to scrape and extract text content from a given URL.
            If the user provides a URL and requests information from it, use this tool to fetch and return the text content.""",
    )

    return scrapper_tool