from pydantic import BaseModel

class LoginRequestDto(BaseModel):
    username: str
    password: str

class SignUpRequestDto(BaseModel):
    username: str
    password: str
    name: str
    email: str

class LoginResponseDto(BaseModel):
    id: int
    username: str
    role: str
    access_token: str
    expired: int
    refresh_token: str

class ResponseMemberInfo(BaseModel):
    username: str
    role: str