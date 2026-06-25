from fastapi import FastAPI

from app.api import jobs, match, resume
from app.database.session import Base, engine
from app.services.seed import seed_demo_jobs

app = FastAPI(title="JobMatch AI")


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
    seed_demo_jobs()


app.include_router(jobs.router, prefix="/api", tags=["jobs"])
app.include_router(resume.router, prefix="/api", tags=["resume"])
app.include_router(match.router, prefix="/api", tags=["match"])


@app.get("/")
def root():
    return {
        "message": "JobMatch AI running",
        "docs": "/docs",
        "health": "/health",
    }

@app.get("/health")
def health():
    return {"status": "ok"}
