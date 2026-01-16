import uuid
from sqlalchemy import Column, ForeignKey, SmallInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base
from .base_user_mixin import UserInfoMixin

class Student(UserInfoMixin, Base):
    __tablename__ = 'students'

    grade_level = Column(SmallInteger, nullable=False)

    # --- SỬA LỖI TẠI ĐÂY ---
    # SAI: ForeignKey("classes.id") -> Vì bảng kia tên là "classrooms"
    # ĐÚNG:
    class_id = Column(UUID(as_uuid=True), ForeignKey("classrooms.id", ondelete="SET NULL"), nullable=True)

    # Relationships
    scores = relationship("Score", back_populates="student", cascade="all, delete-orphan")
    
    # Relationship ngược về lớp (để gọi student.my_class)
    my_class = relationship("ClassRoom", back_populates="students")