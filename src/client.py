import mimetypes
from loguru import logger

from typing import List, Dict, Any
from src.schemas.dto import PresignRequest

import requests

class VideoStorageClient:
    def __init__(self, base_url: str = "http://localhost:8005"):
        """初始化客户端

        Args:
            base_url: API服务基础URL
        """
        self.base_url = base_url
        self.session = requests.Session()

    def generate_presigned_url(self, data: PresignRequest ) -> Dict[str, Any]:
        """生成预签名URL
        """
        url = f"{self.base_url}/videos/presign"
        data = {
            "object_name": data.object_name,
            "original_name": data.original_name,
            "unit_id":data.unit_id,
            "offset": data.offset,
            "expires_in":data.expires_in
        }

        try:
            response = self.session.post(url, json=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"生成预签名URL失败: {e}")
            return {"error": str(e)}


    def upload_file_to_presigned_url(self, presigned_url: str, file_path: str, content_type: str='video/mp4') -> Dict[str, Any]:
        """使用预签名URL上传本地文件"""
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
            return {"msg":"上传成功"}
        except requests.exceptions.RequestException as e:
            print(f"文件上传失败: {e}")
            return {"uploaded": False, "error": str(e)}


    def list_videos(self, skip: int = 0, limit: int = 100) -> List[Dict[str, Any]]:
        """查询视频列表

        Args:
            skip: 跳过记录数
            limit: 返回记录数

        Returns:
            视频列表
        """
        url = f"{self.base_url}/videos/list"
        params = {
            "skip": skip,
            "limit": limit
        }

        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"查询视频列表失败: {e}")
            return []

    def update_video_offset(self, object_name: str, offset: int) -> Dict[str, Any]:
        """更新视频抽帧偏移量"""
        url = f"{self.base_url}/videos/offset"
        data = {
            "object_name": object_name,
            "offset": offset
        }

        try:
            response = self.session.put(url, json=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"更新视频偏移量失败: {e}")
            return {"error": str(e)}

if __name__ == "__main__":
    # 创建客户端实例
    client = VideoStorageClient()

    file_path = "./111/111.mp4"
    dst_path = "001.mp4"

    data=PresignRequest(
        object_name=dst_path,
        original_name=file_path,
        offset= 0,
        unit_id= 'QAWEQSADOADQIAODQWDQWDWQD',
        expires_in= 3600,
    )

    # 运行测试
    url = client.generate_presigned_url(data).get("presigned_url")
    logger.success(f"预处理接口测试成功，url为：{url}")

    aa = client.upload_file_to_presigned_url(
        presigned_url=url,
        file_path=file_path
    )
    logger.success(f"视频成功上传：{aa}")

    bb = client.list_videos(skip=0, limit=100)
    logger.success(f"list接口测试成功：{bb}")

    cc = client.update_video_offset(dst_path, offset=111)
    logger.success(f"update_offset接口测试成功：{cc}")
