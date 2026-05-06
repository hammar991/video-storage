from sqlalchemy.exc import NoResultFound
from sqlmodel import Session,select
from fastapi import HTTPException
from starlette import status

from loguru import logger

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
        """更新视频抽帧偏移量
        
        Args:
            video: 包含object_name和offset的更新数据
            
        Returns:
            更新后的Video对象
            
        Raises:
            HTTPException: 当未找到对应视频时抛出404异常
        """
        statement = select(Video).where(Video.object_name == video.object_name)
        try:
            resp = self.session.exec(statement).one()
            resp.offset = video.offset
            self.session.add(resp)
            self.session.flush()
            logger.info(f"更新视频偏移量: object_name={video.object_name}, offset={video.offset}")
            return resp
        except NoResultFound:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Video not found"
            )

    def get_video_by_id(self, video_id: int) -> Video:
        statement = select(Video).where(Video.id == video_id)
        try:
            return self.session.exec(statement).one()
        except NoResultFound:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Video not found"
            )

    def list_videos(self, skip: int = 0, limit: int = 100):
        statement = select(Video).offset(skip).limit(limit)
        return self.session.exec(statement).all()


    def get_video_by_unit_id(self, unit_id:str):
        statement = (
            select(Video)
            .where(Video.unit_id == unit_id)
            .order_by(Video.created_at.desc())
        )
        return self.session.exec(statement).all()
