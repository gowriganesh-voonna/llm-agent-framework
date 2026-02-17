from app.models import AgentState
import asyncio
from app.utiles.logger import get_logger

logger = get_logger(__name__)

async def responder_agent(state: AgentState) -> AgentState:

    logger.info("Responder agent started")

    await asyncio.sleep(1)

    intent = state.get("intent", "General Intent")
    processed_context = state.get("processed_context")

    # If we have processed web data, use it
    if processed_context:
        answer = processed_context
        logger.info("Using processed context as final answer")

    # Fallback if no web processing happened
    else:
        logger.info("No processed context found, using fallback logic")

        if intent == "Explain Intent":
            answer = "Agentic AI refers to artificial intelligence systems that can autonomously plan and execute tasks to achieve specific goals."

        elif intent == "Instruction Intent":
            answer = "Steps to build agentic AI: 1) Define goal 2) Plan 3) Execute 4) Evaluate."

        elif intent == "Reasoning Intent":
            answer = "Agentic AI can reason about its actions and adapt its plan based on feedback and changing conditions."

        else:
            answer = "Agentic AI is a system capable of planning and acting autonomously."

    state["answer"] = answer
    state["steps"].append(f"Responder step completed for intent: {intent}")

    logger.info("Responder agent finalized answer")

    return state
