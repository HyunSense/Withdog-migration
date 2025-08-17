from fastapi import APIRouter
from app.schemas.user import LoginRequestDto, SignUpRequestDto

router = APIRouter()

@router.post("/login")
async def login(request: LoginRequestDto):

    print(request.model_dump())
    return {"message": "login success"}

@router.post("/signup")
async def signup(request: SignUpRequestDto):
    print(request.model_dump())
    return {"message": "signup success"}