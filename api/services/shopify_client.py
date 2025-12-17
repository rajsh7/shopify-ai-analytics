def run_query(query: str) -> dict:
    """
    Mock Shopify Analytics query executor.
    In real implementation, this would call Shopify Analytics API.
    """

    # Dummy response to simulate analytics output
    return {
        "query_executed": query,
        "results": [
            {"metric": "total_sales", "value": 12345},
            {"metric": "orders", "value": 320},
        ],
    }
