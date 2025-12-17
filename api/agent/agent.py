from api.agent.intent_classifier import classify_intent
from api.agent.shopifyql_builder import build_shopifyql
from api.agent.query_validator import validate_query
from api.agent.response_explainer import explain_response
from api.services.shopify_client import run_query


class AnalyticsAgent:
    def __init__(self):
        pass

    def handle_question(self, question: str) -> dict:
        # 1. Classify intent
        intent = classify_intent(question)

        # 2. Build query (only if analytics-related)
        query = None
        data = None

        if intent == "analytics_query":
            query = build_shopifyql(question)
            validate_query(query)
            data = run_query(query)

        # 3. Explain response
        explanation = explain_response(data)

        # 4. Return structured response
        return {
            "intent": intent,
            "query": query,
            "data": data,
            "explanation": explanation,
        }
