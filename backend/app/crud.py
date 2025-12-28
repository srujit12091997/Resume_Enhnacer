from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
from .models import Resume, JobDescription, AnalysisResult

async def create_resume(db: AsyncSession, filename: str, extracted_text: str) -> Resume:
    r = Resume(original_filename=filename, extracted_text=extracted_text)
    db.add(r)
    await db.commit()
    await db.refresh(r)
    return r

async def get_resume(db: AsyncSession, resume_id: UUID) -> Resume | None:
    res = await db.execute(select(Resume).where(Resume.id == resume_id))
    return res.scalar_one_or_none()

async def create_job(db: AsyncSession, title: str, company: str, raw_text: str, parsed_requirements: dict) -> JobDescription:
    j = JobDescription(title=title, company=company, raw_text=raw_text, parsed_requirements=parsed_requirements)
    db.add(j)
    await db.commit()
    await db.refresh(j)
    return j

async def get_job(db: AsyncSession, job_id: UUID) -> JobDescription | None:
    res = await db.execute(select(JobDescription).where(JobDescription.id == job_id))
    return res.scalar_one_or_none()

async def create_analysis(db: AsyncSession, resume_id: UUID, job_id: UUID, match_score: int, suggestions: dict) -> AnalysisResult:
    a = AnalysisResult(resume_id=resume_id, job_id=job_id, match_score=match_score, suggestions=suggestions)
    db.add(a)
    await db.commit()
    await db.refresh(a)
    return a
