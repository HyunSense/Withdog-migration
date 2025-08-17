from pydantic import BaseModel
from typing import Any, Optional

class CustomResponse(BaseModel):
    code: str
    message: str
    data: Optional[Any] = None

class CustomException(Exception):
    def __init__(self, status_code: int = 400,  code: str = "ER", message: str = "Error"):
        self.status_code = status_code
        self.code = code
        self.message = message