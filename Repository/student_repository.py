from database import Session
from Model.Student import Student




class StudentRepository: 
    def __init__(self):
        self.connection = Session()

    def get_students(self):
        return self.connection.query(Student).all()

    def add_student(self,student:Student):
        self.connection.add(student)
        self.connection.flush()
        model = self.connection.refresh(student)
        self.connection.commit()
        return model

    def update_student(self,roll: str, data: dict):
        student = self.connection.query(Student).filter(Student.roll==roll).first()
        if student is None:
            return

        for key,value in data.items():
            setattr(student,key,value)

        self.connection.merge(student)
        self.connection.refresh(student)
        self.connection.commit()
        return student

    