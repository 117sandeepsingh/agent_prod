import os
from celery import Celery

# Fetch Redis URLs from the environment variables defined in docker-compose.yaml
broker_url = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
result_backend = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")

celery_app = Celery(
    "clinical_worker",
    broker=broker_url,
    backend=result_backend,
    include=["internal.queue.tasks"] # Tells Celery where to look for tasks
)

celery_app.conf.update(
    task_track_started=True,
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
)