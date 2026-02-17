from fastapi import FastAPI, HTTPException
from .models import QuestionRequest, AgentState
from .agent_workflow import graph
from .utiles.logger import get_logger
from fastapi.middleware.cors import CORSMiddleware


logger = get_logger(__name__)

# Initialize the FastAPI app
app = FastAPI(title="Intent-Based AI QA Agent")


# Allow CORS for frontend development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


import os
os.environ["LANGCHAIN_TRACING_V2"] = "true"


@app.post("/ask")
async def ask_question(request: QuestionRequest):

    logger.info(f"Received question for processing: {request.question}")
    try:
        initial_state = {
            "question": request.question,  
            "intent": "",
            "plan": "",
            "answer": "",
            "steps": []
        }

        result = await graph.ainvoke(initial_state)
        logger.info(f"Generated answer: {result['answer']}")

        return {
            "answer": result["answer"],
            "steps": result["steps"]
        }

    except Exception as e:
        logger.error(f"Error processing question: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))




