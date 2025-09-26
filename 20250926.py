from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()
class Student(BaseModel):
    id: int
    name: str
    age: int
    email: Optional[str] = None

students_db = {}

@app.post("/students/", response_model=Student)
def create_student(student: Student):
    if student.id in students_db:
        raise HTTPException(status_code=400, detail="Student already exists")
    students_db[student.id] = student
    return student

@app.get("/students/", response_model=List[Student])
def read_students():
    return list(students_db.values())

@app.get("/students/{student_id}", response_model=Student)
def read_student(student_id: int):
    student = students_db.get(student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, student: Student):
    if student_id != student.id:
        raise HTTPException(status_code=400, detail="ID mismatch")
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    students_db[student_id] = student
    return student

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students_db:
        raise HTTPException(status_code=404, detail="Student not found")
    del students_db[student_id]
    return {"detail": "Student deleted"}