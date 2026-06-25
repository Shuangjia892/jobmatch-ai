from pydantic import BaseModel


class ResumeUploadResponse(BaseModel):
    resume_id: int
    user_id: int
    filename: str
    skills: list[str]
