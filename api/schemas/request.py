from pydantic import BaseModel
from typing import Optional


class QuestionRequest(BaseModel):
    question: str
    store_id: Optional[str] = None
