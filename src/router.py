from fastapi import APIRouter, Query
from typing import List

from src.adapter.s3 import S3Adapter
from src.adapter.sql import get_db_session
from src.service.video_service import VideoService
from src.schemas.entity import Video
from src.schemas.dto import (
    PresignRequest,
    PresignResponse,
    CreateVideoDTO,
    UpdateVideoDTO,
    VideoDownloadFailure,
    VideoDownloadItem,
    VideosByUnitResponse,
)

router = APIRouter()
s3_adapter = S3Adapter()


@router.post("/videos/presign", response_model=PresignResponse)
async def gen_video_presign(request: PresignRequest, upload_auth: bool = True):

    if upload_auth:
        func = s3_adapter.put_presigned_url
    else:
        func = s3_adapter.get_presigned_url

    # 生成预签名URL
    presigned_url = func(
        object_name=request.object_name,
        expires_in=request.expires_in
    )

    video_dto = CreateVideoDTO(
        object_name=request.object_name,
        original_name=request.original_name,
        offset=request.offset,
        unit_id=request.unit_id,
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
    return service.list_videos(skip=skip, limit=limit)


@router.get("/videos/by-unit", response_model=VideosByUnitResponse)
async def list_videos_by_unit_id(
    unit_id: str = Query(...),
    expires_in: int = Query(3600, gt=0)
):
    with get_db_session() as session:
        service = VideoService(session)
        videos = service.get_video_by_unit_id(unit_id=unit_id)

        items: list[VideoDownloadItem] = []
        failed_items: list[VideoDownloadFailure] = []

        for video in videos:
            try:
                url = s3_adapter.get_presigned_url(
                    object_name=video.object_name,
                    expires_in=expires_in,
                )
                items.append(
                    VideoDownloadItem(
                        url=url,
                        offset=video.offset,
                    )
                )
            except Exception as exc:
                failed_items.append(
                    VideoDownloadFailure(
                        object_name=video.object_name,
                        error=str(exc),
                    )
                )

    return VideosByUnitResponse(
        items=items,
        failed_items=failed_items,
    )



@router.put("/videos/offset", response_model=Video)
async def update_video_offset(request: UpdateVideoDTO):
    """更新视频抽帧偏移量

    Args:
        request: 包含object_name和offset的更新数据

    Returns:
        更新后的Video对象
    """
    with get_db_session() as session:
        service = VideoService(session)
    return service.update_video_offset(request)