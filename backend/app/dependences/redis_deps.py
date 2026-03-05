from redis import Redis, from_url
from typing import Annotated
from fastapi import Depends

from app.core import settings

__redis_client: Redis | None = None

def get_redis_client()->Redis:
    """
    Lazy loading function
    
    :return: Global Instance of Redis
    """
    global __redis_client
    if not __redis_client:
        __redis_client = from_url(str(settings.REDIS_URI))
    return __redis_client

RedisDeps = Annotated[Redis, Depends(get_redis_client)]