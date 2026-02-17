from app.models import AgentState
import asyncio
from app.utiles.logger import get_logger


logger = get_logger(__name__)


async def planning_agent(state: AgentState) -> AgentState:


    logger.info(f"Planning agent received state with question: {state['question']}")
    await asyncio.sleep(1)

    

    if "steps" not in state:
        state["steps"] = []

    question = state["question"].lower()
    
    logger.info(f"Planning agent is analyzing the question to determine intent and plan")

    if any(keyword in question for keyword in ["what", "explain","who"]):
        logger.info("Detected keywords for Explanation Intent")
        intent = "Explain Intent"
        requires_web_search = True

    elif any(keyword in question for keyword in ["how", "steps"]):
        logger.info("Detected keywords for Instruction Intent")
        intent = "Instruction Intent"
        requires_web_search = True

    elif "why" in question:
        logger.info("Detected keyword for Reasoning Intent")
        intent = "Reasoning Intent"
        requires_web_search = True
    else:
        logger.info("No specific keywords detected, defaulting to General Intent")
        intent = "General Intent"
        requires_web_search = False

    
    #update state
    state["intent"] = intent
    state["plan"] = f"Plan for {intent}"
    state["requires_web_search"] = requires_web_search
    logger.info(f"Intent: {intent}, Requires Web Search: {requires_web_search}")
    state["steps"].append(f"Planning step for detected intent: {intent}")

    return state
