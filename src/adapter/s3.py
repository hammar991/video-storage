from minio import Minio, S3Error
from datetime import timedelta

from src.core.settings import SETTINGS
from loguru import logger

class S3Adapter:
    def __init__(self):
        kwargs = {
            "endpoint": SETTINGS.s3_url,
            "access_key":SETTINGS.s3_access_key,
            "secret_key":SETTINGS.s3_secret_key,
            "secure" : False
        }
        logger.debug(f"S3 adapter init kwargs: {kwargs}")

        self._client = Minio(**kwargs)
        self._bucket_name = SETTINGS.s3_bucket_name
        self.ensure_bucket_exist()
        buckets = self._client.list_buckets()
        print(f"成功连接，存储桶列表：{buckets}")


    def ensure_bucket_exist(self):
        try:
            if not self._client.bucket_exists(self._bucket_name):
                self._client.make_bucket(self._bucket_name)
                logger.success(f"🪣 Bucket '{self._bucket_name}' 创建成功。")
            else:
                logger.info(f"🪣 Bucket '{self._bucket_name}' 已存在。")
        except S3Error as e:
            logger.error(e)
            raise

    def get_presigned_url(self, object_name: str, expires_in: int = 3600) -> str:
        """下载"""
        try:
            presigned_url = self._client.presigned_get_object(
                bucket_name=self._bucket_name,
                object_name=object_name,
                expires=timedelta(seconds=expires_in)
            )
            logger.info(f"生成预签名URL: {object_name} \n {presigned_url}")
            return presigned_url
        except S3Error as e:
            logger.error(f"生成预签名URL失败: {e}")
            raise

    def put_presigned_url(self, object_name: str, expires_in: int = 3600) -> str:
        """上传"""
        try:
            # 改为 presigned_put_object
            presigned_url = self._client.presigned_put_object(
                bucket_name=self._bucket_name,
                object_name=object_name,
                expires=timedelta(seconds=expires_in)
            )
            logger.info(f"生成预签名URL: {object_name} \n {presigned_url}")
            return presigned_url
        except S3Error as e:
            logger.error(f"生成预签名URL失败: {e}")
            raise
