from fastapi import FastAPI
from api.schemas.request import QuestionRequest
from api.schemas.response import QuestionResponse
from api.agent.agent import AnalyticsAgent

app = FastAPI(title="Shopify AI Analytics API")

agent = AnalyticsAgent()


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/ask", response_model=QuestionResponse)
def ask_question(request: QuestionRequest):
    result = agent.handle_question(request.question)
    return result
