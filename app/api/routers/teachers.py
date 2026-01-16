from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.api.dependencies import get_db
from app.services import teacher_service
from app.schemas import teacher as teacher_schema

router = APIRouter()

@router.post("/", response_model=teacher_schema.TeacherResponse, status_code=status.HTTP_201_CREATED, summary="Create a Teacher")
def create_teacher(teacher_data: teacher_schema.TeacherCreate, db: Session = Depends(get_db)):
    return teacher_service.create_teacher(db=db, teacher_data=teacher_data)

@router.get("/{teacher_id}", response_model=teacher_schema.TeacherResponse, summary="Get a Teacher by ID")
def get_teacher(teacher_id: UUID, db: Session = Depends(get_db)):
    return teacher_service.get_teacher(db=db, teacher_id=teacher_id)

@router.get("/", response_model=List[teacher_schema.TeacherResponse], summary="Get All Teachers")
def get_all_teachers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return teacher_service.get_teachers(db=db, skip=skip, limit=limit)

@router.put("/{teacher_id}", response_model=teacher_schema.TeacherResponse, summary="Update a Teacher")
def update_teacher(teacher_id: UUID, teacher_data: teacher_schema.TeacherUpdate, db: Session = Depends(get_db)):
    return teacher_service.update_teacher(db=db, teacher_id=teacher_id, teacher_data=teacher_data)

@router.delete("/{teacher_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a Teacher")
def delete_teacher(teacher_id: UUID, db: Session = Depends(get_db)):
    teacher_service.delete_teacher(db=db, teacher_id=teacher_id)
    return None
