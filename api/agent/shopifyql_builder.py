def build_shopifyql(question: str) -> str:
    """
    Convert natural language question into a ShopifyQL query.
    """

    q = question.lower()

    if "order" in q:
        return "SELECT orders FROM analytics"

    if "sale" in q or "revenue" in q:
        return "SELECT total_sales FROM analytics"

    return "SELECT * FROM analytics"
