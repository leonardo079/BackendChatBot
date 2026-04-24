from celery import Celery
from app.core.config import settings

celery_app = Celery(
    "petroglyph",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=["app.agents.tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="America/Bogota",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=settings.MAX_PIPELINE_MINUTES * 60,
    worker_prefetch_multiplier=1,
)
