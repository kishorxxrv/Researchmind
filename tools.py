from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

tavily = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def web_search(query: str) -> str:
    """
    Search the web using Tavily.

    Args:
        query: The exact search query to send to the web search engine.

    Returns:
        Search results containing titles, URLs and snippets.
    """

    if not query or not query.strip():
        return "Error: search query cannot be empty."

    results = tavily.search(
        query=query.strip(),
        max_results=5
    )

    output = []

    for result in results.get("results", []):
        title = result.get("title", "No title")
        url = result.get("url", "")
        content = result.get("content", "")

        output.append(
            f"Title: {title}\n"
            f"URL: {url}\n"
            f"Snippet: {content[:500]}\n"
        )

    if not output:
        return "No search results found."

    return "\n---\n".join(output)


@tool
def scrape_url(url: str) -> str:
    """
    Scrape readable text from a webpage.

    Args:
        url: The complete URL to scrape.

    Returns:
        Cleaned webpage text.
    """

    if not url or not url.strip():
        return "Error: URL cannot be empty."

    try:
        response = requests.get(
            url.strip(),
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        return text[:5000]

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"