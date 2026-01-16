from sqlalchemy import Column, String, Boolean, SmallInteger
from sqlalchemy.dialects.postgresql import UUID
import uuid
from app.core.database import Base

# Đây chỉ là cái KHUNG (Template), không phải bảng thật
class UserInfoMixin(Base):
    __abstract__ = True  # <--- QUAN TRỌNG NHẤT
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    email = Column(String(100), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(100), nullable=False)
    gender = Column(SmallInteger, default=1) 
    address = Column(String(255))
    phone = Column(String(20))
    is_active = Column(Boolean, default=True)