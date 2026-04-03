from fastapi import APIRouter, Query
from typing import List

from src.adapter.s3 import S3Adapter
from src.adapter.sql import get_db_session
from src.service.video_service import VideoService
from src.schemas.entity import Video
from src.schemas.dto import PresignRequest, PresignResponse,CreateVideoDTO

router = APIRouter()
s3_adapter = S3Adapter()


@router.post("/videos/presign", response_model=PresignResponse)
async def gen_video_presign(request: PresignRequest):
    # 生成预签名URL
    presigned_url = s3_adapter.get_presigned_url(
        object_name=request.objectname,
        expires_in=request.expires_in
    )
    
    # 创建数据库记录
    from src.schemas.dto import CreateVideoDTO
    
    video_dto = CreateVideoDTO(
        object_name=request.object_name,
        original_name=request.original_name,
        offset=request.offset
    )
    
    with get_db_session() as session:
        service = VideoService(session)
        service.create_video(video_dto)
    
    return PresignResponse(
        presigned_url=presigned_url,
        object_name=request.object_name,
        expires_in=request.expires_in
    )


@router.get("/videos/list", response_model=List[Video])
async def list_by_id(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000)
):
    with get_db_session() as session:
        service = VideoService(session)
        videos = service.list_videos(skip=skip, limit=limit)
    return videos