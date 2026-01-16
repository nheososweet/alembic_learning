from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional

# --- Schemas for ClassRoom ---

# 1. Base schema for ClassRoom
class ClassRoomBase(BaseModel):
    class_name: str = Field(..., max_length=100)
    school_id: UUID = Field(..., description="ID of the school this classroom belongs to")
    teacher_id: Optional[UUID] = Field(None, description="ID of the teacher for this class")

# 2. Schema for creating a new classroom (input)
class ClassRoomCreate(ClassRoomBase):
    pass # No extra fields needed

# 3. Schema for updating a classroom (input)
class ClassRoomUpdate(BaseModel):
    class_name: Optional[str] = Field(None, max_length=100)
    teacher_id: Optional[UUID] = None
    is_active: Optional[bool] = None

# 4. Schema for returning a classroom in responses (output)
class ClassRoomResponse(ClassRoomBase):
    id: UUID
    is_active: bool

    class Config:
        from_attributes = True
