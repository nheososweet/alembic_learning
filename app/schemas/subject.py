from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional

# --- Schemas for Subject ---

# 1. Base schema for Subject
class SubjectBase(BaseModel):
    subject_name: str = Field(..., max_length=100)
    description: Optional[str] = Field(None, max_length=255)

# 2. Schema for creating a new subject (input)
class SubjectCreate(SubjectBase):
    pass # No extra fields needed for creation

# 3. Schema for updating a subject (input)
class SubjectUpdate(BaseModel):
    subject_name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=255)
    is_active: Optional[bool] = None

# 4. Schema for returning a subject in responses (output)
class SubjectResponse(SubjectBase):
    id: UUID
    is_active: bool

    class Config:
        from_attributes = True
