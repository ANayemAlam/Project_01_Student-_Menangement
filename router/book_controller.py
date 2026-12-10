from fastapi import APIRouter,status
from schema import BookResponse,BookUpdate,BookCreate
from service.book_service import BookService

router = APIRouter(prefix="/book",tags=["Books management System"])
@router.post("/book",response_model=BookResponse,status_code=status.HTTP_201_CREATED)
def add_book(book: BookCreate):
    service = BookService()
    return service.add_book(book)

@router.get("/all")
def get_all_books():
    service = BookService()
    return service.get_all_books()

@router.get("search/{roll}")
def search_book(roll:str):
    service = BookService()
    service.get_book_by_id(roll)


@router.patch("/update/{id}",status_code=status.HTTP_200_OK)

def update_book(id:int,book:BookUpdate):
    service = BookService()
    return service.update_book(id)


@router.delete("/delete/{id}")
def delete_book(id:int):
    service = BookService()
    book = service.get_book_by_id(id)
    if not book:
        return "Book not found"
    return{
        "message":"Book deleted successfully",
        "book":book}
