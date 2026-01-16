from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional

from .base_user_schema import UserBaseMixin 

# --- Schemas for Teacher ---

# 1. Base schema inheriting common user fields
class TeacherBase(UserBaseMixin):
    subject_specialization: str = Field(..., description="The subject the teacher specializes in")

# 2. Schema for creating a new teacher (input)
class TeacherCreate(TeacherBase):
    password: str = Field(..., min_length=6, description="Teacher's password")

# 3. Schema for updating a teacher (input)
# All fields are optional
class TeacherUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=2, max_length=100)
    gender: Optional[int] = Field(None, description="1: Male, 0: Female")
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    is_active: Optional[bool] = None
    subject_specialization: Optional[str] = None

# 4. Schema for returning a teacher in responses (output)
class TeacherResponse(TeacherBase):
    id: UUID

    class Config:
        from_attributes = True
