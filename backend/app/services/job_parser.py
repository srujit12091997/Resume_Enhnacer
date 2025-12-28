import re
from collections import Counter

COMMON_SKILLS = [
    "python", "fastapi", "flask", "django", "postgresql", "sql", "aws", "gcp", "azure",
    "docker", "kubernetes", "react", "javascript", "typescript", "rest", "graphql",
    "microservices", "ci/cd", "pytest", "linux", "redis", "kafka"
]

def parse_job_requirements(raw_text: str) -> dict:
    text = raw_text.lower()
    found = [s for s in COMMON_SKILLS if s in text]

    words = re.findall(r"[a-zA-Z][a-zA-Z\-/]{3,}", text)
    freq = Counter(words)
    top_keywords = [w for w, _ in freq.most_common(30)]

    return {
        "skills": sorted(set(found)),
        "top_keywords": top_keywords,
    }
