def build_prompt(resume_text: str, job_text: str, job_meta: dict, company_meta: dict) -> str:
    return f"""
You are an expert resume coach and technical recruiter.

JOB TITLE: {job_meta.get("title")}
COMPANY: {job_meta.get("company")}

JOB DESCRIPTION:
{job_text}

PARSED REQUIREMENTS:
{job_meta.get("parsed_requirements")}

COMPANY RESEARCH:
{company_meta}

RESUME:
{resume_text}

TASK:
1) Suggest 6-10 resume bullet points that the candidate can add or adapt.
2) Each suggestion must be specific, impact-oriented, and aligned with the job requirements.
3) For each bullet, explain WHY it improves fit.
4) Return JSON with fields:
   - match_score (0-100)
   - suggestions (list of objects with bullet, reason, section, keywords)
   - missing_keywords (list)

Return JSON only.
""".strip()
