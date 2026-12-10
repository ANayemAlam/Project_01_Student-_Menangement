from database import Session, engine
from Model.book import Book

class BookRepository:
    def __init__(self):
        self.connection = Session()




    def add_book(self, book: Book):
        self.connection.add(book)
        self.connection.flush()
        model =  self.connection.refresh(book)
        self.connection.commit()
        return model


    def get_all_books(self):
        return self.connection.query(Book).all()

    def get_book_by_id(self, book_id: int):
        return self.connection.query(Book).filter(Book.id == book_id).first()



    def update_book(self, book:str,data:dict):
        book = self.connection.query(Book).filter(Book.id == book).first()

        if book is None:
            return

        for key, value in data.items():
            setattr(book, key, value)
        self.connection.commit()
        self.connection.refresh(book)
        return book



    def delete_book(self, book_id: int):
        book = self.connection.query(Book).filter(Book.id == book_id).delete()

        if book:
            self.connection.delete(book)
            self.connection.commit()
        return book


