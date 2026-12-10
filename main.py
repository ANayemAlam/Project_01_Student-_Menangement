from fastapi import FastAPI
from database import engine,Base
from Model.book import Book
from router.book_controller import router

Base.metadata.create_all(engine)
app = FastAPI(title="Library Management System")
app.include_router(router)

