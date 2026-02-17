from pydantic import BaseModel, validator
from typing import Any, Dict, List, TypedDict


class QuestionRequest(BaseModel):
    question: str

      
    @validator("question")
    def question_not_empty(cls, value):
        if not value.strip():
            raise ValueError("Question cannot be empty.")
        return value


class AgentState(TypedDict, total=False):
    question: str
    intent: str
    plan: str
    requires_web_search: bool
    raw_context: Dict[str, Any]
    processed_context: str
    answer: str
    steps: List[str]
