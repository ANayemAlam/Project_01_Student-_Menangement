from fastapi import APIRouter,status

from schema import StudentCreate,StudentResponse, StudentUpdate
from Service.student_service import StudentService

router = APIRouter(prefix="/students",tags=["Student"])

@router.get("/list")
def get_all_students():
    service = StudentService()
    return service.get_students()

@router.post("/student",response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def add_student(student_create:StudentCreate):
    service=StudentService()
    return service.add_student(student_create)


@router.patch("/student/{roll}",status_code=status.HTTP_200_OK)
def update_student(roll: str, student_update:StudentUpdate):
    service = StudentService()
    return service.update_student(roll,student_update)