from pydantic_settings import BaseSettings
from pathlib import Path
from loguru import logger

root_path = Path(__file__).parent.resolve().parent.parent
logger.debug(f"root_path: {root_path}")

class Settings(BaseSettings):
    sql_db_url: str = ""
    s3_url: str = ""
    s3_access_key: str = ""
    s3_secret_key: str = ""
    s3_bucket_name: str = ""

    class Config:
        env_file=str(root_path / ".env")

try:
    SETTINGS = Settings()
    logger.debug(SETTINGS.sql_db_url)
except Exception as e:
    logger.error(e)
    exit()