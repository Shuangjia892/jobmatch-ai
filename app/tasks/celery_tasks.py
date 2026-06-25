from app.tasks.celery_app import celery_app


@celery_app.task(name="crawler.fetch_jobs")
def fetch_jobs(keyword: str = "Python Developer") -> dict:
    return {
        "keyword": keyword,
        "status": "queued",
        "message": "Crawler integration placeholder. Add Scrapy/Playwright spiders here.",
    }
