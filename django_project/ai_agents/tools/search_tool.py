from langchain.tools import tool
import requests

@tool("web_search", return_direct=False)
def web_search_tool(query: str) -> str:
    """
    Performs a simple web search using DuckDuckGo's API (no key required).
    """
    try:
        response = requests.get("https://api.duckduckgo.com/", params={"q": query, "format": "json"})
        data = response.json()
        return data.get("AbstractText") or "No relevant results found."
    except Exception:
        return "Search failed due to a network error."
