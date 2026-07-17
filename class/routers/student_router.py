from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from services.student_service import get_all_student,create_student
from database import get_db
from schemas.student_schema import CreateNewStudent

router = APIRouter(prefix=("/students"),tags=["enroll"])

@router.get("/")
def get_students(db: Session = Depends(get_db)):
    students = get_all_student(db)

    return {
        "statusCode": 200,
        "message": "Lấy danh sách sinh viên thành công!",
        "data": students,
        "error": None,
        "path": "/students"
    }

@router.post("/", status_code=201)
def create_student_endpoint(
        student: CreateNewStudent,
        db: Session = Depends(get_db)
):

    result = create_student(db, student)

    if isinstance(result, dict):

        if result["error"] == "CLASS_NOT_FOUND":
            return {
                "statusCode": 404,
                "message": "Không tìm thấy lớp học!",
                "data": None,
                "error": "ERR-CLASS-01",
                "path": "/students"
            }

        if result["error"] == "STUDENT_EXIST":
            return {
                "statusCode": 400,
                "message": "Mã sinh viên đã tồn tại!",
                "data": None,
                "error": "ERR-STUDENT-01",
                "path": "/students"
            }

    return {
        "statusCode": 201,
        "message": "Thêm mới sinh viên thành công!",
        "data": result,
        "error": None,
        "path": "/students"
    }