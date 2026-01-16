from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional

from .base_user_schema import UserBaseMixin 

# --- Schemas for Student ---

# 1. Base schema with fields common to create and response
# It inherits all fields from UserBaseMixin (full_name, email, etc.)
class StudentBase(UserBaseMixin):
    grade_level: int = Field(..., ge=1, le=12, description="Grade level from 1 to 12")
    class_id: Optional[UUID] = Field(None, description="ID of the classroom the student belongs to")

# 2. Schema for creating a new student (input)
# Inherits from StudentBase and adds the password
class StudentCreate(StudentBase):
    password: str = Field(..., min_length=6, description="User's password")

# 3. Schema for updating a student (input)
# All fields are optional
class StudentUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=2, max_length=100)
    gender: Optional[int] = Field(None, description="1: Male, 0: Female")
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    is_active: Optional[bool] = None
    grade_level: Optional[int] = Field(None, ge=1, le=12)
    class_id: Optional[UUID] = None

# 4. Schema for returning a student in responses (output)
# Inherits from StudentBase and adds the student's own ID
class StudentResponse(StudentBase):
    id: UUID

    class Config:
        from_attributes = True
