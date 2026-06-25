import re
import shutil
from dataclasses import dataclass
from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException, UploadFile

from app.core.config import get_settings

SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}
KNOWN_SKILLS = {
    "python",
    "fastapi",
    "django",
    "flask",
    "sql",
    "postgresql",
    "mysql",
    "redis",
    "docker",
    "kubernetes",
    "celery",
    "scrapy",
    "playwright",
    "pandas",
    "numpy",
    "machine learning",
    "deep learning",
    "nlp",
    "tensorflow",
    "pytorch",
    "react",
    "vue",
    "typescript",
    "javascript",
    "aws",
    "linux",
}


@dataclass
class ParsedResume:
    filename: str
    path: str
    text: str
    skills: list[str]


async def parse_resume_upload(file: UploadFile) -> ParsedResume:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Only pdf, docx and txt resumes are supported")

    settings = get_settings()
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    safe_name = f"{uuid4().hex}{suffix}"
    target_path = settings.upload_dir / safe_name

    with target_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = extract_text(target_path)
    return ParsedResume(
        filename=file.filename or safe_name,
        path=str(target_path),
        text=text,
        skills=extract_skills(text),
    )


def extract_text(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".txt":
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise HTTPException(status_code=500, detail="pypdf is required to parse PDF resumes") from exc

        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if suffix == ".docx":
        try:
            from docx import Document
        except ImportError as exc:
            raise HTTPException(status_code=500, detail="python-docx is required to parse DOCX resumes") from exc

        document = Document(str(path))
        return "\n".join(paragraph.text for paragraph in document.paragraphs)

    raise HTTPException(status_code=400, detail="Unsupported resume format")


def extract_skills(text: str) -> list[str]:
    normalized = re.sub(r"[^a-zA-Z0-9+#.]+", " ", text).lower()
    found = []
    for skill in sorted(KNOWN_SKILLS):
        if re.search(rf"\b{re.escape(skill)}\b", normalized):
            found.append(skill.title() if len(skill) > 3 else skill.upper())
    return found
