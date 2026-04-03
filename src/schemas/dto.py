from pydantic import BaseModel


class CreateVideoDTO(BaseModel):
    objectname: str
    original_name: str
    file_size: int
    offset: int = 0

class UpdateVideoDTO(BaseModel):
    objectname: str
    offset: int = 0

class PresignRequest(BaseModel):
    objectname: str
    expires_in: int = 3600

class PresignResponse(BaseModel):
    presigned_url: str
    objectname: str
    expires_in: int
