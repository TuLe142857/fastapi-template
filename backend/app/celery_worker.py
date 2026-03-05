from celery import Celery
from app.core import settings

celery_worker = Celery(
    broker=str(settings.get_redis_uri(1)),
    backend=str(settings.get_redis_uri(1)),    
)