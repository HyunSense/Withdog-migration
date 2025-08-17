from pydantic import BaseModel, ConfigDict
from typing import List

class PlaceRead(BaseModel):
    id: int
    name: str
    address: str
    price: int
    phone: str
    thumbnail_url: str
    # model_config...: Pydentic v2, ORM 객체를 Pydantic 모델로 매핑해주는 설정
    # Pydentic v1, Config.orm_mode = True 사용
    model_config = ConfigDict(from_attributes=True)

class PlaceImageRead(BaseModel):
    id: int
    name: str
    image_url: str
    image_position: int
    model_config = ConfigDict(from_attributes=True)

class PlaceBlogRead(BaseModel):
    title: str
    description: str
    blog_url: str
    image_url: str
    model_config = ConfigDict(from_attributes=True)

class FilterCategoryRead(BaseModel):
    id: int
    name: str
    display_name: str
    model_config = ConfigDict(from_attributes=True)

class FilterOptionRead(BaseModel):
    id: int
    value: str
    display_name: str
    filter_category: FilterCategoryRead
    model_config = ConfigDict(from_attributes=True)

class PlaceFilterRead(BaseModel):
    id: int
    filter_option: FilterOptionRead
    model_config = ConfigDict(from_attributes=True)

class PlaceDetailRead(BaseModel):
    id: int
    name: str
    price: int
    address_part1: str
    address_part2: str
    phone: str = ""
    reservation_url: str = ""
    images: List[PlaceImageRead] = []
    blogs: List[PlaceBlogRead] = []
    filters: List[PlaceFilterRead] = []
    model_config = ConfigDict(from_attributes=True)

