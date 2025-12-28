from io import BytesIO
import pdfplumber
from docx import Document

def extract_text_from_pdf(data: bytes) -> str:
    with pdfplumber.open(BytesIO(data)) as pdf:
        parts = []
        for p in pdf.pages:
            txt = p.extract_text() or ""
            parts.append(txt)
        return "\n".join(parts).strip()

def extract_text_from_docx(data: bytes) -> str:
    doc = Document(BytesIO(data))
    return "\n".join([p.text for p in doc.paragraphs if p.text]).strip()

def extract_resume_text(filename: str, data: bytes) -> str:
    lower = filename.lower()
    if lower.endswith(".pdf"):
        return extract_text_from_pdf(data)
    if lower.endswith(".docx"):
        return extract_text_from_docx(data)
    raise ValueError("Unsupported file type. Upload a PDF or DOCX.")
