from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.api.dependencies import get_db
from app.services import school_service
from app.schemas import school as school_schema

router = APIRouter()

@router.post("/", response_model=school_schema.SchoolResponse, status_code=status.HTTP_201_CREATED, summary="Create a School")
def create_school(school_data: school_schema.SchoolCreate, db: Session = Depends(get_db)):
    return school_service.create_school(db=db, school_data=school_data)

@router.get("/{school_id}", response_model=school_schema.SchoolResponse, summary="Get a School by ID")
def get_school(school_id: UUID, db: Session = Depends(get_db)):
    return school_service.get_school(db=db, school_id=school_id)

@router.get("/", response_model=List[school_schema.SchoolResponse], summary="Get All Schools")
def get_all_schools(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return school_service.get_schools(db=db, skip=skip, limit=limit)

@router.put("/{school_id}", response_model=school_schema.SchoolResponse, summary="Update a School")
def update_school(school_id: UUID, school_data: school_schema.SchoolUpdate, db: Session = Depends(get_db)):
    return school_service.update_school(db=db, school_id=school_id, school_data=school_data)

@router.delete("/{school_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a School")
def delete_school(school_id: UUID, db: Session = Depends(get_db)):
    school_service.delete_school(db=db, school_id=school_id)
    return None
