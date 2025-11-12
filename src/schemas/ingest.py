from pydantic import BaseModel
from typing import Literal

class UploadParams(BaseModel):
    chunk_strategy: Literal["sliding", "section"] = "sliding"
    chunk_size: int = 512
    overlap: int = 64
