from typing import Optional
from pydantic import BaseModel

class BookCreate(BaseModel):
    name: str
    author: str
    isbn: str
    price: float
    quantity: int

class BookUpdate(BaseModel):
    name: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None
    author: Optional[str]=None
    isbn: Optional[str]=None



class BookResponse(BookCreate):
    id: int
    class Config:
        from_attributes = True

