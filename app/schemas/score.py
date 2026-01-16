from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional

# Import other response schemas to be nested
from .student import StudentResponse
from .subject import SubjectResponse

# --- Schemas for Score ---

# 1. Base schema for Score
class ScoreBase(BaseModel):
    score_value: int = Field(..., ge=0, le=100, description="Score value from 0 to 100")
    student_id: UUID = Field(..., description="ID of the student")
    subject_id: UUID = Field(..., description="ID of the subject")

# 2. Schema for creating a new score (input)
class ScoreCreate(ScoreBase):
    pass # No extra fields needed

# 3. Schema for updating a score (input)
class ScoreUpdate(BaseModel):
    score_value: Optional[int] = Field(None, ge=0, le=100)
    is_active: Optional[bool] = None
    # It usually doesn't make sense to change the student or subject of a score

# 4. Schema for returning a score in responses (output)
class ScoreResponse(ScoreBase):
    id: UUID
    is_active: bool

    class Config:
        from_attributes = True

# 5. A more detailed response schema including nested objects
class ScoreDetailResponse(ScoreResponse):
    student: Optional[StudentResponse] = None
    subject: Optional[SubjectResponse] = None
