from pydantic import BaseModel


class CreateVideoDTO(BaseModel):
    object_path: str
    original_name: str
    unit_id: str
    offset: int = 0

class UpdateVideoDTO(BaseModel):
    object_path: str
    offset: int = 0

class PresignRequest(BaseModel):
    object_path: str
    original_name: str
    offset: int = 0
    unit_id: str
    expires_in: int = 3600

class PresignResponse(BaseModel):
    presigned_url: str
    object_path: str
    expires_in: int
