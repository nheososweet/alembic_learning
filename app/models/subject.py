import uuid
from sqlalchemy import Column, ForeignKey, String, Boolean, SmallInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base

class Subject(Base):
    __tablename__ = "subjects"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    subject_name = Column(String(100), nullable=False)
    description = Column(String(255))
    is_active = Column(Boolean, default=True)

    # Relationships
    scores = relationship("Score", back_populates="subject", cascade="all, delete-orphan")