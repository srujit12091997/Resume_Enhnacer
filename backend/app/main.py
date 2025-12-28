from fastapi import FastAPI, UploadFile, File, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession

from app.config import settings
from app.database import get_db
from app import crud
from app.schemas import ResumeOut, JobCreateIn, JobOut, AnalyzeIn, AnalyzeOut, Suggestion
from app.services.resume_parser import extract_resume_text
from app.services.job_parser import parse_job_requirements
from app.services.analysis_service import run_analysis

app = FastAPI(title="Resume Enhancer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_list(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"ok": True}


@app.post("/resume/upload", response_model=ResumeOut)
async def upload_resume(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
):
    data = await file.read()
    text = extract_resume_text(file.filename, data)

    r = await crud.create_resume(db, file.filename, text)

    return ResumeOut(id=r.id, original_filename=r.original_filename)


@app.post("/job/create", response_model=JobOut)
async def create_job(payload: JobCreateIn, db: AsyncSession = Depends(get_db)):
    parsed = parse_job_requirements(payload.raw_text)

    job = await crud.create_job(
        db,
        payload.title,
        payload.company,
        payload.raw_text,
        parsed,
    )

    return JobOut(
        id=job.id,
        title=job.title,
        company=job.company,
        parsed_requirements=job.parsed_requirements,
    )


@app.post("/analyze", response_model=AnalyzeOut)
async def analyze(payload: AnalyzeIn, db: AsyncSession = Depends(get_db)):
    resume = await crud.get_resume(db, payload.resume_id)
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")

    job = await crud.get_job(db, payload.job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    result = await run_analysis(
        resume_text=resume.extracted_text,
        job_text=job.raw_text,
        job_meta={
            "title": job.title,
            "company": job.company,
            "parsed_requirements": job.parsed_requirements,
        },
    )

    return AnalyzeOut(
        analysis_id=f"{resume.id}-{job.id}",
        match_score=result["match_score"],
        suggestions=[Suggestion(**s) for s in result["suggestions"]],
        latex_bullets=result["latex_bullets"],
        missing_keywords=result["missing_keywords"],
    )

