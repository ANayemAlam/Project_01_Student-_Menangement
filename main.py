from fastapi import FastAPI
from Model.Student import Student
from database import Base,engine
from Router.student_controller import router

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Student API")
app.include_router(router)