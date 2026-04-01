from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    sql_db_url: str = ""
    s3_url: str = ""
    s3_access_key: str = ""
    s3_secret_key: str = ""
    s3_bucket_name: str = ""


SETTINGS = Settings()