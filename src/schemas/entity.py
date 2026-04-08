from sqlmodel import SQLModel, Field
from datetime import datetime
from sqlalchemy import func

from loguru import logger

class Video(SQLModel,table=True):
    __tablename__ = "video"

    id: int =Field(default=None, primary_key=True)
    object_path: str = Field(unique=True, index=True, description="MinIO里的文件路径")
    original_name: str
    unit_id: str = Field(index=True)
    offset: int = Field(default=0, description="视频抽帧偏移量")
    created_at: datetime = Field(default=func.now())
    updated_at: datetime = Field(default=func.now())


def init_db(engine):
    SQLModel.metadata.create_all(engine)
