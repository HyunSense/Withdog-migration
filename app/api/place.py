from fastapi import APIRouter, status, Depends
from app.db.base import session_local
from sqlalchemy.orm import Session
from app.crud.place import get_place, get_place_with_images_and_blogs_and_filters
from app.schemas.common import CustomResponse

router = APIRouter()

# yield: 해당 라인 실행 후, 함수를 호출한 쪽으로 제어를 넘김
# 함수에서 값을 하나씩 반환하고 함수 실행을 잠시 멈추고 다음 호출 때 다시 이어서 실행 해주는 키워드
# 이러한 함수를 제네레이터(generator) 라고 함

def get_db():
    db = session_local()
    try:
        yield db # 의존성 주입 사용 
    finally:
        db.close()

# 장소 저장

# 장소 수정

# 장소 전체 조회 (page, size)
# @router.get("/places", status_code=status.HTTP_200_OK)
# def read_places(db=Depends(get_db)):
#     return 

# 장소 상세 조회

# 1. FastAPI가 요청 받을 때, get_db() 실행
# 2. get_db()에서 yield db로 반환된 DB 세션(Session 객체)을 라우터 함수의 db 파라미터에 주입(Depends)
@router.get("/places/{id}", response_model=CustomResponse)
# @router.get("/places/{id}")
def read_place(id: int, db: Session = Depends(get_db)):
    place = get_place_with_images_and_blogs_and_filters(id, db)
    return get_place_with_images_and_blogs_and_filters(id, db)