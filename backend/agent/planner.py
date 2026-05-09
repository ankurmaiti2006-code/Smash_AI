async def plan_scraping(query: str) -> list[str]:
    """Always scrape Amazon and Flipkart only."""
    return ["amazon", "flipkart"]