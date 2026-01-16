import uuid
from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.core.database import Base

class School(Base):
    __tablename__ = "schools"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    name = Column(String(255), nullable=False, unique=True)
    address = Column(String(255), nullable=True)

    # Relationship: A school can have multiple classrooms
    classrooms = relationship("ClassRoom", back_populates="school", cascade="all, delete-orphan")
