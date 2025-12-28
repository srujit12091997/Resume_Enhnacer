from typing import Dict, List
from .latex_formatter import bullet_to_latex


async def run_analysis(
    resume_text: str,
    job_text: str,
    job_meta: dict,
) -> Dict:

    suggestions = [
        {
            "bullet": "Built REST APIs using FastAPI with request validation and pagination",
            "reason": "Matches backend API development responsibilities",
            "section": "Experience",
            "keywords": ["FastAPI", "REST"],
        },
        {
            "bullet": "Designed PostgreSQL schemas and optimized SQL queries for performance",
            "reason": "Demonstrates database optimization skills",
            "section": "Experience",
            "keywords": ["PostgreSQL", "SQL"],
        },
        {
            "bullet": "Containerized backend services using Docker for consistent deployments",
            "reason": "Shows DevOps and deployment experience",
            "section": "Experience",
            "keywords": ["Docker"],
        },
    ]

    missing_keywords = ["kubernetes", "redis"]

    latex_bullets = [
        bullet_to_latex(s["bullet"], s["keywords"])
        for s in suggestions
    ]

    return {
        "match_score": 72,
        "suggestions": suggestions,
        "latex_bullets": latex_bullets,
        "missing_keywords": missing_keywords,
    }
