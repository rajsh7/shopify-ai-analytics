from pydantic import BaseModel
from typing import Any, Optional


class QuestionResponse(BaseModel):
    intent: str
    query: Optional[str] = None
    data: Optional[Any] = None
    explanation: Optional[str] = None
