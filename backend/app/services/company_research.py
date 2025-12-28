# Stub for MVP. Later connect web search (Tavily/SerpAPI/Bing).
# Keep deterministic so the app works end-to-end.

async def research_company(company: str, title: str) -> dict:
    return {
        "company": company,
        "role_title": title,
        "likely_focus": ["execution", "ownership", "scalability"],
        "notes": "Plug a real web search API later to enrich products/tech/culture."
    }
