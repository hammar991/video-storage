import requests
import json
from typing import List, Dict, Any

class VideoStorageClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        """初始化客户端
        
        Args:
            base_url: API服务基础URL
        """
        self.base_url = base_url
        self.session = requests.Session()
    
    def generate_presigned_url(self, object_path: str, original_name: str, offset: int = 0, expires_in: int = 60) -> Dict[str, Any]:
        """生成预签名URL
        
        Args:
            object_path: S3对象名称
            original_name: 原始文件名
            offset: 视频抽帧偏移量
            expires_in: URL过期时间（秒）
            
        Returns:
            包含预签名URL的响应数据
        """
        url = f"{self.base_url}/videos/presign"
        data = {
            "object_path": object_path,
            "original_name": original_name,
            "unit_id":"qweqeqwe",
            "offset": offset,
            "expires_in": expires_in
        }
        
        try:
            response = self.session.post(url, json=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"生成预签名URL失败: {e}")
            return {"error": str(e)}
    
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
    
    def test_all_endpoints(self):
        """测试所有接口
        """
        print("=== 测试开始 ===")
        
        # 测试生成预签名URL
        print("\n1. 测试生成预签名URL")
        presign_response = self.generate_presigned_url(
            object_path="test-video.mp4",
            original_name="测试视频.mp4",
            offset=0,
            expires_in=3600
        )
        print(f"响应: {json.dumps(presign_response, indent=2, ensure_ascii=False)}")
        
        # 测试查询视频列表
        print("\n2. 测试查询视频列表")
        videos = self.list_videos(skip=0, limit=10)
        print(f"视频数量: {len(videos)}")
        if videos:
            print("前3个视频:")
            for video in videos[:3]:
                print(json.dumps(video, indent=2, ensure_ascii=False))
        
        print("\n=== 测试结束 ===")

if __name__ == "__main__":
    # 创建客户端实例
    client = VideoStorageClient()
    
    # 运行测试
    client.test_all_endpoints()
