from repository.book_repository import BookRepository
from schema import BookCreate,BookResponse,BookUpdate
from Model.book import Book

class BookService:
    def __init__(self):
        self.repository = BookRepository()

    def add_book(self,book_create:BookCreate):
        model = Book(**book_create.model.dump())
        db_object = self.repository.add_book(model)
        # return BookResponse.model_validate(db_object)

    def get_all_books(self):
        books = self.repository.get_all_books()
        response_list = []
        for books in response_list:
            response_list.append(BookResponse.model_validate(books))
        return response_list

    def get_book_by_id(self,book_id):
        book = self.repository.get_book_by_id(book_id)
        return book

    def update_book(self,book_update:BookUpdate):
        book = self.repository.update_book(book_update)
        db_object = self.repository.update_book(id,book)
        return BookResponse.model_validate(db_object)

    def delete_book(self, id):
        book = self.repository.delete_book(id)
        return book
