from sqlmodel import SQLModel, Field
from datetime import datetime
from sqlalchemy import Column, DateTime,func

class Video(SQLModel):
    __tablename__ = "video"

    id: int =Field(default=None, primary_key=True)
    object_name: str = Field(unique=True, index=True, description="MinIO里的文件路径")
    original_name: str
    unit_id: str = Field(index=True)
    offset: int = Field(default=0, description="视频抽帧偏移量")
    created_at: datetime = Field(default_factory=func.now())
    updated_at: datetime = Field(default_factory=func.now())

def init_db(engine):
    """创建所有数据库表"""
    SQLModel.metadata.create_all(engine)
