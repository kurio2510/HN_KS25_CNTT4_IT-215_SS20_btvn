from sqlalchemy.orm import Session,joinedload
from models.classroom import ClassRoomModel 
from models.student import StudentModel

def get_all_student(db:Session):
    return db.query(StudentModel).options(
        joinedload(StudentModel.classroom)
    ).all()

def create_student(db:Session,new_student):
    classroom = db.query(ClassRoomModel).filter(
        ClassRoomModel.id == new_student.class_id
    ).first()

    if classroom is None:
        return {
            "error": "CLASS_NOT_FOUND"
        }

    old_student = db.query(StudentModel).filter(
        StudentModel.student_code == new_student.student_code
    ).first()

    if old_student:
        return {
            "error": "STUDENT_EXIST"
        }

    new = StudentModel(
        student_code=new_student.student_code,
        full_name=new_student.full_name,
        email=new_student.email,
        class_id=new_student.class_id
    )

    db.add(new)
    db.commit()
    db.refresh(new)

    return new