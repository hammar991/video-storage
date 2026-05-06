import mimetypes
from typing import Any, Dict, List

import requests
from loguru import logger

from src.schemas.dto import PresignRequest


class VideoStorageClient:
    def __init__(self, base_url: str = "http://localhost:8005"):
        """Initialize the API client."""
        self.base_url = base_url
        self.session = requests.Session()

    def generate_presigned_url(self, data: PresignRequest) -> Dict[str, Any]:
        """Generate an upload presigned URL."""
        url = f"{self.base_url}/videos/presign"
        payload = {
            "object_name": data.object_name,
            "original_name": data.original_name,
            "unit_id": data.unit_id,
            "offset": data.offset,
            "expires_in": data.expires_in,
        }

        try:
            response = self.session.post(url, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as exc:
            print(f"Generate presigned URL failed: {exc}")
            return {"error": str(exc)}

    def upload_file_to_presigned_url(
        self,
        presigned_url: str,
        file_path: str,
        content_type: str = "video/mp4",
    ) -> Dict[str, Any]:
        """Upload a local file with a presigned URL."""
        if content_type is None:
            content_type = mimetypes.guess_type(file_path)[0] or "application/octet-stream"

        try:
            with open(file_path, "rb") as file_obj:
                response = self.session.put(
                    presigned_url,
                    data=file_obj,
                    headers={"Content-Type": content_type},
                    timeout=120,
                )
            response.raise_for_status()
            return {"msg": "upload success"}
        except requests.exceptions.RequestException as exc:
            print(f"Upload file failed: {exc}")
            return {"uploaded": False, "error": str(exc)}

    def list_videos(self, skip: int = 0, limit: int = 100) -> List[Dict[str, Any]]:
        """List stored videos."""
        url = f"{self.base_url}/videos/list"
        params = {
            "skip": skip,
            "limit": limit,
        }

        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as exc:
            print(f"List videos failed: {exc}")
            return []

    def list_videos_by_unit(self, unit_id: str, expires_in: int = 3600) -> Dict[str, Any]:
        """List video download URLs by unit_id."""
        url = f"{self.base_url}/videos/by-unit"
        params = {
            "unit_id": unit_id,
            "expires_in": expires_in,
        }

        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as exc:
            print(f"List videos by unit failed: {exc}")
            return {
                "items": [],
                "failed_items": [
                    {
                        "object_name": unit_id,
                        "error": str(exc),
                    }
                ],
            }

    def update_video_offset(self, object_name: str, offset: int) -> Dict[str, Any]:
        """Update the offset of a stored video."""
        url = f"{self.base_url}/videos/offset"
        payload = {
            "object_name": object_name,
            "offset": offset,
        }

        try:
            response = self.session.put(url, json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as exc:
            print(f"Update video offset failed: {exc}")
            return {"error": str(exc)}


if __name__ == "__main__":
    import os

    client = VideoStorageClient()

    src_path = r"C:\Users\user\Pictures\video"

    # tag = 2
    # for file_name in os.listdir(src_path):
    #     print(file_name)
    #
    #     dst_path = f"00{tag}.mp4"
    #     file_path = os.path.join(src_path, file_name)
    #
    #     # file_path = r"C:\Users\user\Downloads\太阳升起城市日出延时-src_hd_爱给网_aigei_com.mp4"
    #     # dst_path = "太阳升起城市日出延时.mp4"
    #
    #     data = PresignRequest(
    #         object_name=dst_path,
    #         original_name=file_path,
    #         offset=0,
    #         unit_id="QAWEQSADOADQIAODQWDQWDWQD",
    #         expires_in=3600,
    #     )
    #
    #     presign_resp = client.generate_presigned_url(data)
    #     url = presign_resp.get("presigned_url")
    #     logger.success(f"Presign test succeeded: {url}")
    #
    #     upload_resp = client.upload_file_to_presigned_url(
    #         presigned_url=url,
    #         file_path=file_path,
    #     )
    #     logger.success(f"Upload test succeeded: {upload_resp}")
    #
    #     list_resp = client.list_videos(skip=0, limit=100)
    #     logger.success(f"List test succeeded: {list_resp}")
    #
    #     tag += 1

    unit_resp = client.list_videos_by_unit(
        unit_id="QAWEQSADOADQIAODQWDQWDWQD",
        expires_in=3600,
    )
    logger.success(f"List by unit test succeeded: {unit_resp}")

    # update_resp = client.update_video_offset(dst_path, offset=111)
    # logger.success(f"Update offset test succeeded: {update_resp}")