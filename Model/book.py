from sqlalchemy import Column, Integer, String, Float

from database import Base


class Book(Base):
    __tablename__ = 'book'
    id = Column(Integer,primary_key=True,autoincrement=True )
    name = Column(String(50))
    author = Column(String(50))
    isbn = Column(Integer,unique=True)
    price = Column(Float)
    quantity = Column(Integer)