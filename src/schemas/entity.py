from sqlmodel import SQLModel, Field
from datetime import datetime
from sqlalchemy import func, Column, DateTime

class Video(SQLModel,table=True):
    __tablename__ = "video"

    id: int =Field(default=None, primary_key=True)
    object_name: str = Field(unique=True, index=True, description="MinIO里的文件路径")
    original_name: str
    unit_id: str = Field(index=True)
    offset: int = Field(default=0, description="视频抽帧偏移量")
    created_at: datetime = Field(default=func.now())
    updated_at: datetime | None = Field(
        default=None,
        sa_column_kwargs={
            "server_default": func.now(),  # INSERT 时数据库自动填时间
            "onupdate": func.now(),  # UPDATE 时 SQLAlchemy 自动注入时间
        }
    )


def init_db(engine):
    SQLModel.metadata.create_all(engine)