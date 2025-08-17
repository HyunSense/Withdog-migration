# SQLAlchemy 2.x 부터 도입된 방식

# from sqlalchemy.orm import DeclarativeBase
# class Base(DeclarativeBase):
#     pass

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:0000@localhost:3306/withdog"
engine = create_engine(DATABASE_URL, echo=True)
session_local = sessionmaker(autocommit=False, autoflush=True, bind=engine)
