from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.user import User
from app.schemas.resume import ResumeUploadResponse
from app.services.parser import parse_resume_upload

router = APIRouter()


@router.post("/resume/upload", response_model=ResumeUploadResponse)
async def upload_resume(
    file: UploadFile = File(...),
    name: str = Form("Demo User"),
    email: str = Form("demo@example.com"),
    db: Session = Depends(get_db),
):
    parsed = await parse_resume_upload(file)
    user = User(
        name=name,
        email=email,
        resume_path=parsed.path,
        resume_text=parsed.text,
        skills=",".join(parsed.skills),
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return ResumeUploadResponse(
        resume_id=user.id,
        user_id=user.id,
        filename=parsed.filename,
        skills=parsed.skills,
    )
