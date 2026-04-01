from sqlmodel import SQLModel, Field


class Video(SQLModel):
    __tablename__ = "video"

    id:int =Field(default=None, primary_key=True)

