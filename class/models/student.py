from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

class StudentModel(Base):
    __tablename__ = "students"

    id = Column(Integer,index=True,autoincrement=True,primary_key=True)
    student_code = Column(String(60),nullable=False)
    full_name = Column(String(120),nullable=False)
    email = Column(String(60),nullable=False,unique=True)
    
    class_id = Column(Integer,ForeignKey("classrooms.id"))

    classroom = relationship(
        "ClassRoomModel",
        back_populates="student"
    )