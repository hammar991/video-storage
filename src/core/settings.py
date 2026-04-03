from pydantic_settings import BaseSettings
from loguru import logger

class Settings(BaseSettings):
    sql_db_url: str = ""
    s3_url: str = ""
    s3_access_key: str = ""
    s3_secret_key: str = ""
    s3_bucket_name: str = ""

    class Config:
        env_file = ".env"

try:
    SETTINGS = Settings()
except Exception as e:
    logger.error(e)
    exit()
