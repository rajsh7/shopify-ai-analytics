def validate_query(query: str) -> bool:
    """
    Basic safety validation for ShopifyQL queries.
    """

    if not query:
        return False

    forbidden_keywords = ["DROP", "DELETE", "UPDATE", "INSERT"]

    upper_query = query.upper()
    for keyword in forbidden_keywords:
        if keyword in upper_query:
            return False

    return True
