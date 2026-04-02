from pydantic import BaseModel


class CreateVideoDTO(BaseModel):
    objectname: str
    original_name: str
    file_size: int
    offset: int = 0

class UpdateVideoDTO(BaseModel):
    objectname: str
    offset: int = 0