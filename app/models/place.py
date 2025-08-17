# SQLAlchemy 2.x 부터 도입된 방식
# from sqlalchemy.orm import DeclarativeBase
# class Base(DeclarativeBase):
#     pass


from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, DateTime, BigInteger, ForeignKey

Base = declarative_base()

# Current TimeStamp, on Update Current TimeStamp models 계층에서 적용가능한지 체크 필요

class Place(Base):
    __tablename__ = "places"
    # primary_key만 있으면 auto_increment 자동설정, 명시적으로 autoincrement=True
    id = Column(BigInteger, primary_key = True)
    name = Column(String)
    thumbnail_url = Column(String)
    price = Column(Integer)
    address_part1 = Column(String)
    address_part2 = Column(String)
    phone = Column(String)
    reservation_url = Column(String)
    description = Column(String)
    created_at = Column(DateTime(timezone=True))
    updated_at = Column(DateTime(timezone=True))

    # relationship: JPA lazy loading 방식과 비슷, Place는 기본적으로 lazy로 작동
    # back_populates 옵션은 양방향 관계 옵션, 설정 없을시 기본 단방향
    images = relationship("PlaceImage", back_populates="place")
    blogs = relationship("PlaceBlog", back_populates="place")
    filters = relationship("PlaceFilter", back_populates="place")

class PlaceImage(Base):
    __tablename__ = "place_images"
    id = Column(BigInteger, primary_key = True)
    place_id = Column(BigInteger, ForeignKey("places.id")) # ForeignKey("테이블.컬럼")
    name = Column(String)
    image_url = Column(String)
    image_position = Column(Integer)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    place = relationship("Place", back_populates="images")

class PlaceBlog(Base):
    __tablename__ = "place_blogs"
    id = Column(BigInteger, primary_key = True)
    place_id = Column(BigInteger, ForeignKey("places.id")) # ForeignKey("테이블.컬럼")
    title = Column(String)
    blog_url = Column(String)
    image_url = Column(String)
    description = Column(String)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)
    place = relationship("Place", back_populates="blogs")

class FilterCategory(Base):
    __tablename__ = "filter_categories"
    id = Column(Integer, primary_key = True)
    name = Column(String)
    display_name = Column(String)

class FilterOption(Base):
    __tablename__ = "filter_options"
    id = Column(Integer, primary_key = True)
    filter_category_id = Column(Integer, ForeignKey("filter_categories.id"))
    value = Column(String)
    display_name = Column(String)
    filter_category = relationship("FilterCategory")


class PlaceFilter(Base):
    __tablename__ = "place_filters"
    id = Column(BigInteger, primary_key = True)
    place_id = Column(BigInteger, ForeignKey("places.id"))
    filter_option_id = Column(Integer, ForeignKey("filter_options.id"))
    place = relationship("Place", back_populates="filters")
    filter_option = relationship("FilterOption")