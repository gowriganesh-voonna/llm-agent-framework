from tavily import TavilyClient
import os
import asyncio
from dotenv import load_dotenv

load_dotenv()
def tavily_api_key():
    tavily_key = os.getenv("TAVILY_SEARCH_API")
    if not tavily_key:
        raise ValueError("TAVILY_SEARCH_API environment variable not set")
    return TavilyClient(api_key=tavily_key)