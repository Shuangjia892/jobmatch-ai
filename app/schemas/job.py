from datetime import datetime

from pydantic import BaseModel, ConfigDict


class JobCreate(BaseModel):
    title: str
    company: str
    location: str = ""
    salary: str = ""
    skills: str = ""
    description: str
    url: str = ""


class JobRead(JobCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
