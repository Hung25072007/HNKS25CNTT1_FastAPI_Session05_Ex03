""" 
    Input: API POST /registrations nhận student_id và course_id
    Output:
    Nếu hợp lệ: thêm đăng ký mới và trả về thông tin đăng ký
    Nếu không hợp lệ: trả về thông báo lỗi phù hợp
    Đề xuất giải pháp
    Nhận dữ liệu từ Request Body.
    Kiểm tra học viên và khóa học có tồn tại không
    Kiểm tra học viên đã đăng ký khóa học chưa
    Kiểm tra khóa học còn chỗ hay không
    Nếu hợp lệ thì thêm đăng ký mới và trả về kết quả
 """

from fastapi import FastAPI, HTTPException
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


class Registration(BaseModel):
    student_id: int
    course_id: int


@app.post("/registrations", status_code=201)
def create_registration(registration: Registration):

    found = False
    for student in students:
        if student["id"] == registration.student_id:
            found = True

    if found == False:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    found = False
    capacity = 0

    for item in courses:
        if item["id"] == registration.course_id:
            found = True
            capacity = item["capacity"]

    if found == False:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )
    
    for item in registrations:
        if item["student_id"] == registration.student_id and item["course_id"] == registration.course_id:
            raise HTTPException(
                status_code=400,
                detail="Student already registered this course"
            )

    count = 0
    for item in registrations:
        if item["course_id"] == registration.course_id:
            count += 1

    if count >= capacity:
        raise HTTPException(
            status_code=400,
            detail="Course is full"
        )

    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }

    registrations.append(new_registration)

    return new_registration