"""
Test case chứng minh lỗi logic
STT	|Dữ liệu gửi lên (Request Body)	|Kết quả hiện tại	|Kết quả đúng mong muốn	|Lỗi phát hiện
1	|{"student_id": "SV001", "course_id": 1}	|API vẫn tạo thêm bản ghi mới	|Báo lỗi: "Học viên SV001 đã đăng ký khóa học 1" (HTTP 400)	|Không kiểm tra đăng ký trùng
2	|{"student_id": "SV002", "course_id": 1}	|API vẫn tạo thêm bản ghi mới	|Báo lỗi: "Học viên SV002 đã đăng ký khóa học 1" (HTTP 400)	|Không kiểm tra đăng ký trùng

"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()
enrollments = [
    {"id": 1, "student_id": "SV001", "course_id": 1},
    {"id": 2, "student_id": "SV002", "course_id": 1},
]


class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int


@app.post("/enrollments")
def create_enrollment(enrollment: EnrollmentCreate):
    for e in enrollments:
        if (
            e.get("student_id").lower() == enrollment.student_id.lower()
            and e.get("course_id") == enrollment.course_id
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Học viên {enrollment.student_id} "
                + f"đã đăng ký khóa học {enrollment.course_id}",
            )

    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id,
    }
    enrollments.append(new_enrollment)
    return {
        "status_code": 201,
        "message": "Enroll successfully",
        "data": new_enrollment,
    }
