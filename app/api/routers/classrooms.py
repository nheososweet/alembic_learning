from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.api.dependencies import get_db
from app.services import classroom_service
from app.schemas import classroom as classroom_schema

router = APIRouter()

@router.post("/", response_model=classroom_schema.ClassRoomResponse, status_code=status.HTTP_201_CREATED, summary="Create a Classroom")
def create_classroom(classroom_data: classroom_schema.ClassRoomCreate, db: Session = Depends(get_db)):
    return classroom_service.create_classroom(db=db, classroom_data=classroom_data)

@router.get("/{classroom_id}", response_model=classroom_schema.ClassRoomResponse, summary="Get a Classroom by ID")
def get_classroom(classroom_id: UUID, db: Session = Depends(get_db)):
    return classroom_service.get_classroom(db=db, classroom_id=classroom_id)

@router.get("/", response_model=List[classroom_schema.ClassRoomResponse], summary="Get All Classrooms")
def get_all_classrooms(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return classroom_service.get_classrooms(db=db, skip=skip, limit=limit)

@router.put("/{classroom_id}", response_model=classroom_schema.ClassRoomResponse, summary="Update a Classroom")
def update_classroom(classroom_id: UUID, classroom_data: classroom_schema.ClassRoomUpdate, db: Session = Depends(get_db)):
    return classroom_service.update_classroom(db=db, classroom_id=classroom_id, classroom_data=classroom_data)

@router.delete("/{classroom_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a Classroom")
def delete_classroom(classroom_id: UUID, db: Session = Depends(get_db)):
    classroom_service.delete_classroom(db=db, classroom_id=classroom_id)
    return None
