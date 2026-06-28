from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field
import random
from datetime import datetime

app = FastAPI()

mocks_data = [
    {
        "code": "HV00326",
        "full_name": "Nguyen Van A",
        "email": "vana@example.com",
        "age": 20,
        "phone": "0987654321",
        "course": "python",
        "note": "Muon hoc lop buoi toi"
    }
]


class Student(BaseModel):
    full_name: str = Field(..., min_length=3,
                           description="Họ và tên không được để trống và phải trên 3 ký tự")
    email: EmailStr
    age: int = Field(...,
                     ge=15, le=60, description="Độ tuổi sẽ sẽ phải ở độ tuổi từ 15 đến 60")
    phone: str = Field(..., pattern=r"^\d{10,11}$",
                       description="Số điện thoại sẽ phải có độ dài 10 đến 11 số")
    course: str
    note: str | None = Field(default=None,  max_length=200)


@app.post("/students/register")
def register_student(student: Student):
    current_year = str(datetime.now().year)[2:]
    code_student = ""
    while True:
        random_number = f"{random.randint(0, 999):03d}"
        code = f"HV{current_year}{random_number}"
        code_exists = any(student["code"] ==
                          code_student for student in mocks_data)
        if not code_exists:
            code_student = code
            break
    new_student = {
        "code": code_student,
        "full_name": student.full_name,
        "email": student.email,
        "age": student.age,
        "phone": student.phone,
        "course": student.course,
        "note": student.note
    }
    mocks_data.append(new_student)
    return {
        "message": f"Đã đăng ký thành công sinh viên với mã sinh viên {code_student}",
        "data": new_student
    }
