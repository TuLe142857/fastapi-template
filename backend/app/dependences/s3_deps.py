from typing import Annotated
from fastapi import Depends

from app.core import settings

import boto3
from mypy_boto3_s3 import S3Client

__s3_client: S3Client | None = None

def get_s3_client() -> S3Client:
    global __s3_client
    if not __s3_client:
        __s3_client = boto3.client(
            aws_access_key_id=settings.S3_ACCESS_KEY,
            aws_secret_access_key=settings.S3_SECRET_KEY.get_secret_value(),
            endpoint_url=settings.S3_ENDPOINT_URL
        )
    return __s3_client

S3Deps = Annotated[S3Client, Depends(get_s3_client)]