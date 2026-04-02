import uuid

def get_uuid_filename() -> str:
    return f"{uuid.uuid4().hex}.mp4"