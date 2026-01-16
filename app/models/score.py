import uuid
from sqlalchemy import Column, ForeignKey, String, Boolean, SmallInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base

class Score(Base):
    __tablename__ = "scores"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    score_value = Column(SmallInteger, nullable=False)
    is_active = Column(Boolean, default=True)

    # Link tới Student
    student_id = Column(UUID(as_uuid=True), ForeignKey("students.id", ondelete="CASCADE"))
    student = relationship("Student", back_populates="scores")

    # SỬA: Link tới Subject (Thay vì lưu string tên môn)
    subject_id = Column(UUID(as_uuid=True), ForeignKey("subjects.id", ondelete="CASCADE"))
    subject = relationship("Subject", back_populates="scores")