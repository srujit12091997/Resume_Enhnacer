from typing import Any, Dict

class LLMClient:
    async def generate_json(self, prompt: str) -> Dict[str, Any]:
        """
        Stub: returns deterministic output so the app runs end-to-end.
        Replace this method later with your chosen LLM provider.
        """
        suggestions = [
            {
                "bullet": "Built and maintained REST APIs with FastAPI, implementing request validation, pagination, and structured error handling to improve reliability.",
                "reason": "Directly aligns with backend API responsibilities and demonstrates FastAPI proficiency.",
                "section": "Experience",
                "keywords": ["FastAPI", "REST", "validation"]
            },
            {
                "bullet": "Designed PostgreSQL schemas and optimized SQL queries (indexes, query plans) to reduce latency and improve throughput for critical endpoints.",
                "reason": "Highlights strong PostgreSQL performance experience commonly required for backend roles.",
                "section": "Experience",
                "keywords": ["PostgreSQL", "SQL", "indexes", "performance"]
            },
            {
                "bullet": "Collaborated with frontend engineers to define API contracts and integrate React UIs with backend services using clear OpenAPI documentation.",
                "reason": "Shows cross-functional collaboration and smooth React↔API delivery.",
                "section": "Experience",
                "keywords": ["React", "OpenAPI", "contracts"]
            },
            {
                "bullet": "Containerized services with Docker and added CI checks to standardize builds and reduce deployment issues.",
                "reason": "Signals modern engineering practices and improves ATS keyword alignment.",
                "section": "Experience",
                "keywords": ["Docker", "CI/CD"]
            },
            {
                "bullet": "Implemented unit and integration tests for API endpoints and data access layers to improve confidence during refactors.",
                "reason": "Testing is commonly expected; this demonstrates quality ownership.",
                "section": "Experience",
                "keywords": ["testing", "integration tests"]
            },
            {
                "bullet": "Improved observability with structured logging and metrics to detect bottlenecks and guide performance improvements in production.",
                "reason": "Shows real-world operational maturity and backend ownership.",
                "section": "Experience",
                "keywords": ["observability", "logging", "metrics"]
            },
        ]
        return {
            "match_score": 72,
            "suggestions": suggestions,
            "missing_keywords": ["kubernetes", "redis"]
        }
