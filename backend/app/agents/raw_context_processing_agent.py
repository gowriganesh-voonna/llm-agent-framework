from google import genai
from google.genai import types
from app.config.google_config import gemini_api_key
from app.utiles.logger import get_logger
from app.models import AgentState
import asyncio

logger = get_logger(__name__)
client = gemini_api_key()


async def process_raw_context_agent(state: AgentState) -> AgentState:

    logger.info("Raw context processing agent started")

    await asyncio.sleep(1)

    raw_context = state.get("raw_context", {})
    texts = []

    for item in raw_context.get("results", []):
        raw = item.get("raw_content")
        if raw:
            texts.append(raw)

    combined_context = "\n".join(texts)

    prompt = f"""
You are an expert AI systems architect.

Using the context below, generate a detailed and structured explanation.

User Question:
{state["question"]}

Instructions:
- Provide a comprehensive explanation.
- Include clear headings.
- Use bullet points where appropriate.
- Explain technical concepts.
- Include real-world examples.
- If applicable, mention tools like LangChain, LangGraph, RAG, etc if not applicable not mention it.
- Maximum 400 words.
- Do NOT say "based on the context provided".

Context:
{combined_context}
"""


    logger.info("Sending combined context to Gemini")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
        temperature=0.8,
    )
    )

    # Store processed content in state
    state["processed_context"] = response.text

    state["steps"].append("Raw context processed using Gemini")

    state["answer"] = response.text

    logger.info("Processed context stored in state")


    return state
