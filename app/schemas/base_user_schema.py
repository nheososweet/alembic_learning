from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from uuid import UUID

# Đây là class Cha, chứa các field chung
# Tương đương với UserInfoMixin bên Model
class UserBaseMixin(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    gender: int = Field(1, description="1: Nam, 0: Nữ")
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    is_active: bool = True