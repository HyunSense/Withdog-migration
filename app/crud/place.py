from app.models.place import Place
from app.schemas.common import CustomException, CustomResponse
from app.schemas.place import PlaceDetailRead
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select


# 상태 저장이 필요없으므로 Class X

def get_all_places(db: Session):
    # SQLAlchemy ORM 쿼리
    return db.query(Place).all()

def get_place(place_id: int, db: Session):
    return db.query(Place).get(place_id)

def get_place_with_images_and_blogs_and_filters(place_id: int, db: Session):
    # SqlAlchemy 1.x ~
    # return db.query(Place).options(joinedload(Place.images)).filter(Place.id == place_id)

    # SqlAlchemy 2.x ~
    # session.scalars()는 내부적으로 session.execute(...).scalars() 로 동작
    # join(): 여러 row 반환, 결과 중복, ORM 관계 자동으로 채워지지 않을 수 있음
    # options(joinedload(...)): JPA의 eager와 비슷 내부적으로 left outer join
    stmt = select(Place).options(joinedload(Place.images), joinedload(Place.blogs)).where(Place.id == place_id)
    # one(), first() -> 매핑된 객체 기준이 아닌 쿼리의 실제 rows에 따라 결정
    # first()로 객체 하나만 받아도 연관 엔티티는 모두 포함
    orm_obj = db.scalars(stmt).first()
    if not orm_obj:
        raise CustomException(status_code=400, code="NP", message="Not Exist Place")

    # model_validate: ORM, dict 등 타입을 pydantic 모델로 변환(검증) 함수
    # 타입 검증, 필드 누락 체크, 기본값 등 검증 로직 수행
    # Pydantic 모델의 속성에 model_config 설정이 필요
    return PlaceDetailRead.model_validate(orm_obj)