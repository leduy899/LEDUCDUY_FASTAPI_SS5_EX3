# Input API: Một JSON object bao gồm student_id (int) và course_id (int).

# Output khi thành công: HTTP Status code 201 Created và thông tin phiếu đăng ký vừa tạo (bao gồm id mới).

# Output khi thất bại:

# 404 Not Found: Nếu student_id hoặc course_id không tồn tại.

# 400 Bad Request (hoặc 409 Conflict): Nếu học viên đã đăng ký khóa học đó hoặc khóa học đã đủ sĩ số.

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]

class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int

@app.post("/registrations")
def create_registration(reg: RegistrationCreate):
    student = next((s for s in students if s["id"] == reg.student_id), None)
    course = next((c for c in courses if c["id"] == reg.course_id), None)
    
    if not student or not course:
        return "Student or Course not found"

    already_registered = any(r["student_id"] == reg.student_id and r["course_id"] == reg.course_id for r in registrations)
    if already_registered:
        return "Student already registered this course"

    count = len([r for r in registrations if r["course_id"] == reg.course_id])
    if count >= course["capacity"]:
        return "Course is full"

    new_id = len(registrations) + 1
    new_reg = {"id": new_id, "student_id": reg.student_id, "course_id": reg.course_id}
    registrations.append(new_reg)
    
    return new_reg
