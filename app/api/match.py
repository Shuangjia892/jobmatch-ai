from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.job import Job
from app.models.match import MatchResult
from app.models.user import User
from app.schemas.match import MatchRequest, MatchResponse
from app.services.recommender import rank_jobs_for_resume

router = APIRouter()


@router.post("/match", response_model=List[MatchResponse])
def match_jobs(payload: MatchRequest, db: Session = Depends(get_db)):
    user = db.get(User, payload.user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.resume_text:
        raise HTTPException(status_code=400, detail="User has no parsed resume text")

    jobs = db.query(Job).all()
    ranked = rank_jobs_for_resume(user.resume_text, jobs, payload.top_n)

    responses: list[MatchResponse] = []
    for job, score in ranked:
        result = MatchResult(user_id=user.id, job_id=job.id, score=score)
        db.add(result)
        responses.append(
            MatchResponse(
                job_id=job.id,
                job=job.title,
                company=job.company,
                score=round(score, 2),
            )
        )

    db.commit()
    return responses
