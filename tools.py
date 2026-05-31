from langchain.tools import tool
from tavily import TavilyClient
from bs4 import BeautifulSoup
from dotenv import load_dotenv
import requests
import os

load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)

@tool
def web_search(query: str) -> str:
    """
    Search the web for relevant information.
    """

    results = tavily.search(
        query=query,
        max_results=5
    )

    output = []

    for item in results["results"]:
        output.append(
            f"""
Title: {item['title']}
URL: {item['url']}
Snippet: {item['content'][:300]}
"""
        )

    return "\n-----------------\n".join(output)


@tool
def scrape_url(url: str) -> str:
    """
    Scrape webpage content.
    """

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent":
                "Mozilla/5.0"
            }
        )

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        for tag in soup(
            ["script", "style", "nav", "footer"]
        ):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        return text[:3000]

    except Exception as e:
        return f"Error: {str(e)}"