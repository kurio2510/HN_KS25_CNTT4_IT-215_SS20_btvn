from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class ClassRoomModel(Base):
    __tablename__ = "classrooms"

    id = Column(Integer,index=True,autoincrement=True,primary_key=True)
    class_code	= Column(String(60),nullable=False,unique=True)
    class_name = Column(String(120),nullable=False)

    student = relationship(
        "StudentModel",
        back_populates="classroom"
    )
