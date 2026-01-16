import uuid
from sqlalchemy import Column, String, Boolean, SmallInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base
from .base_user_mixin import UserInfoMixin
class Teacher(UserInfoMixin, Base):
    __tablename__ = 'teachers'

    subject_specialization = Column(String(100), nullable=False)
    
    # Relationships
    classes = relationship("ClassRoom", back_populates="teacher", cascade="all, delete-orphan")