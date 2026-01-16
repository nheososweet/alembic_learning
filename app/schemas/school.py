from pydantic import BaseModel, Field
from uuid import UUID
from typing import Optional

# --- Schemas for School ---

# 1. Base schema
class SchoolBase(BaseModel):
    name: str = Field(..., max_length=255)
    address: Optional[str] = Field(None, max_length=255)

# 2. Schema for creation
class SchoolCreate(SchoolBase):
    pass

# 3. Schema for update
class SchoolUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = Field(None, max_length=255)

# 4. Schema for response
class SchoolResponse(SchoolBase):
    id: UUID

    class Config:
        from_attributes = True
