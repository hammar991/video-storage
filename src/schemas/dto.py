from pydantic import BaseModel


class CreateVideoDTO(BaseModel):
    object_name: str
    original_name: str
    unit_id: str
    offset: int = 0

class UpdateVideoDTO(BaseModel):
    object_name: str
    offset: int = 0

class PresignRequest(BaseModel):
    object_name: str
    original_name: str
    offset: int = 0
    unit_id: str
    expires_in: int = 3600

class PresignResponse(BaseModel):
    presigned_url: str
    object_name: str
    expires_in: int
