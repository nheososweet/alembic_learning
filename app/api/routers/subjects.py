from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.api.dependencies import get_db
from app.services import subject_service
from app.schemas import subject as subject_schema

router = APIRouter()

@router.post("/", response_model=subject_schema.SubjectResponse, status_code=status.HTTP_201_CREATED, summary="Create a Subject")
def create_subject(subject_data: subject_schema.SubjectCreate, db: Session = Depends(get_db)):
    return subject_service.create_subject(db=db, subject_data=subject_data)

@router.get("/{subject_id}", response_model=subject_schema.SubjectResponse, summary="Get a Subject by ID")
def get_subject(subject_id: UUID, db: Session = Depends(get_db)):
    return subject_service.get_subject(db=db, subject_id=subject_id)

@router.get("/", response_model=List[subject_schema.SubjectResponse], summary="Get All Subjects")
def get_all_subjects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return subject_service.get_subjects(db=db, skip=skip, limit=limit)

@router.put("/{subject_id}", response_model=subject_schema.SubjectResponse, summary="Update a Subject")
def update_subject(subject_id: UUID, subject_data: subject_schema.SubjectUpdate, db: Session = Depends(get_db)):
    return subject_service.update_subject(db=db, subject_id=subject_id, subject_data=subject_data)

@router.delete("/{subject_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a Subject")
def delete_subject(subject_id: UUID, db: Session = Depends(get_db)):
    subject_service.delete_subject(db=db, subject_id=subject_id)
    return None
