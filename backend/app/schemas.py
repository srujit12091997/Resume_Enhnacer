from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID


class ResumeOut(BaseModel):
    id: UUID
    original_filename: str


class JobCreateIn(BaseModel):
    title: str
    company: str
    raw_text: str


class JobOut(BaseModel):
    id: UUID
    title: str
    company: str
    parsed_requirements: dict


class AnalyzeIn(BaseModel):
    resume_id: UUID
    job_id: UUID


class Suggestion(BaseModel):
    bullet: str
    reason: str
    section: Optional[str] = None
    keywords: List[str] = []


class AnalyzeOut(BaseModel):
    analysis_id: str
    match_score: int
    suggestions: List[Suggestion]
    latex_bullets: List[str]
    missing_keywords: List[str]
