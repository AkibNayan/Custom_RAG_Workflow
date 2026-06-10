from langchain.tools import tool


@tool
def get_latest_news(query: str) -> str:
    """Get the latest WNBA news and updates"""
    # Your news api here
    return "Latest: The WNBA announced expanded playoff format for 2025..."

