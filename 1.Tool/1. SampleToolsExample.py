from ddgs import DDGS
from langchain_core.tools import tool


@tool
def duckduckgo_search(query: str) -> str:
    """Search the web using DuckDuckGo for current information."""
    results = DDGS().text(query, max_results=5)
    return "\n\n".join(
        f"{r['title']}: {r['body']} ({r['href']})" for r in results
    )

# Test the custom tool
print(duckduckgo_search.invoke("Artificial Integlligence news"))