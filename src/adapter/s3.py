from minio import Minio, S3Error

from src.core.settings import SETTINGS
from loguru import logger

class S3Adapter:
    def __init__(self):
        kwargs = {
            "endpoint_url": SETTINGS.s3_url,
            "access_key":SETTINGS.access_key,
            "secret_key":SETTINGS.s3_secret_key,
        }
        logger.debug(f"S3 adapter init kwargs: {kwargs}")

        self._client = Minio(**kwargs)
        self._bucket = SETTINGS.s3_bucket_name
        self.ensure_bucket_exist()

    def ensure_bucket_exist(self):
        pass

    def add_object(self):
        pass
