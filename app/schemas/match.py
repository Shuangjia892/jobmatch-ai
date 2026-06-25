from pydantic import BaseModel, Field


class MatchRequest(BaseModel):
    user_id: int
    top_n: int = Field(default=5, ge=1, le=50)


class MatchResponse(BaseModel):
    job_id: int
    job: str
    company: str
    score: float
