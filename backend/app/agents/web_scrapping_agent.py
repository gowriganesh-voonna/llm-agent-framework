from dotenv import load_dotenv
from tavily import TavilyClient
from app.utiles.logger import get_logger
from app.config.tavily_config import tavily_api_key
from app.models import AgentState
import asyncio

load_dotenv()

logger = get_logger(__name__)

tavily_client = tavily_api_key()


async def web_scrapping_agent(state: AgentState) -> AgentState:

    logger.info(f"Web Scrapping agent received question: {state['question']}")

    await asyncio.sleep(1)

    query = state["question"]

    response = tavily_client.search(
        query=query,
        search_depth="advanced",
        max_results=3,
        include_raw_content=False,
        include_images=False,
        include_answer=True,
    )

    # Store raw context in state
    state["raw_context"] = response

    state["steps"].append("Web search executed using Tavily")

    logger.info("Web Scrapping agent stored raw_context in state")

    return state
