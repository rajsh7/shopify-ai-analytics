def classify_intent(question: str) -> str:
    """
    Classify user intent from natural language question.
    """

    q = question.lower()

    analytics_keywords = [
        "sales",
        "revenue",
        "orders",
        "order",
        "analytics",
        "performance",
        "metrics",
        "growth",
        "count",
        "total",
    ]

    for keyword in analytics_keywords:
        if keyword in q:
            return "analytics_query"

    return "unknown"
