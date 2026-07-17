from pydantic import BaseModel, Field

class CreateNewStudent(BaseModel):
    student_code: str = Field(min_length=3, max_length=20)
    full_name: str = Field(min_length=2, max_length=100)
    email: str
    class_id: int = Field(ge=1)

