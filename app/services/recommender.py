from app.models.job import Job
from app.services.embedding import similarity_scores


def rank_jobs_for_resume(resume_text: str, jobs: list[Job], top_n: int) -> list[tuple[Job, float]]:
    if not jobs:
        return []

    job_texts = [
        " ".join([job.title, job.company, job.skills or "", job.description or ""])
        for job in jobs
    ]
    scores = similarity_scores(resume_text, job_texts)
    ranked = sorted(zip(jobs, scores), key=lambda item: item[1], reverse=True)
    return ranked[:top_n]
