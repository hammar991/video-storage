from sqlalchemy.exc import NoResultFound
from sqlmodel import Session,select
from fastapi import HTTPException

from src.schemas.entity import Video
from src.schemas.dto import CreateVideoDTO,UpdateVideoDTO


class VideoService:
    def __init__(self, session:Session):
        self.session = session

    def create_video(self, video: CreateVideoDTO):
        entity = Video(
            object_name = video.object_name,
            original_name = video.original_name,
            unit_id = video.unit_id,
            offset = video.offset,
        )
        self.session.add(entity)

    def update_video_offset(self, video: UpdateVideoDTO):
        statement = select(Video).where(Video.object_name == video.object_name)
        try:
            resp = self.session.exec(statement).one()
            resp.offset = video.offset
            self.session.add(resp)
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Video not found")

    def get_video_by_id(self, video_id: int) -> Video:
        statement = select(Video).where(Video.id == video_id)
        try:
            return self.session.exec(statement).one()
        except NoResultFound:
            raise HTTPException(status_code=404, detail="Video not found")

    def list_videos(self, skip: int = 0, limit: int = 100):
        statement = select(Video).offset(skip).limit(limit)
        return self.session.exec(statement).all()
