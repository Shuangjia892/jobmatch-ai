from app.database.session import SessionLocal
from app.models.job import Job


DEMO_JOBS = [
    {
        "title": "Python Developer",
        "company": "Google",
        "location": "Dublin",
        "salary": "EUR 50k-70k",
        "skills": "Python, SQL, Docker, FastAPI",
        "description": "Build backend APIs, data pipelines and internal services using Python, FastAPI, PostgreSQL and Docker.",
        "url": "https://careers.google.com/",
    },
    {
        "title": "Data Engineer",
        "company": "Amazon",
        "location": "London",
        "salary": "GBP 60k-85k",
        "skills": "Python, SQL, Spark, AWS",
        "description": "Design scalable data pipelines and analytics workflows on AWS using Python, SQL and distributed data tools.",
        "url": "https://www.amazon.jobs/",
    },
    {
        "title": "AI Engineer",
        "company": "OpenAI",
        "location": "Remote",
        "salary": "Competitive",
        "skills": "Python, NLP, Machine Learning, PyTorch",
        "description": "Prototype NLP systems, evaluate model outputs and ship AI features with strong Python engineering practices.",
        "url": "https://openai.com/careers/",
    },
    {
        "title": "Frontend Engineer",
        "company": "Meta",
        "location": "Dublin",
        "salary": "EUR 55k-75k",
        "skills": "React, TypeScript, JavaScript",
        "description": "Create polished frontend experiences with React, TypeScript and modern web tooling.",
        "url": "https://www.metacareers.com/",
    },
]


def seed_demo_jobs():
    db = SessionLocal()
    try:
        if db.query(Job).count() > 0:
            return
        db.add_all(Job(**payload) for payload in DEMO_JOBS)
        db.commit()
    finally:
        db.close()
