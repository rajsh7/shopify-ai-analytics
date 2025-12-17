def explain_response(data: dict) -> str:
    """
    Convert raw analytics data into a human-readable explanation.
    """

    if not data:
        return "No data returned from analytics query."

    if "error" in data:
        return f"An error occurred while fetching analytics: {data['error']}"

    if isinstance(data, list):
        return f"The query returned {len(data)} records."

    return "Analytics data was successfully retrieved."
