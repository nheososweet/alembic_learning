from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

# Import dependencies, services, and schemas from their new locations
from app.api.dependencies import get_db
from app.services import student_service
from app.schemas import student as student_schema

# Create the router
router = APIRouter()

@router.post(
    "/",
    response_model=student_schema.StudentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new student"
)
def create_new_student(
    student_data: student_schema.StudentCreate, 
    db: Session = Depends(get_db)
):
    """
    Creates a new student record in the database.
    """
    return student_service.create_student(db=db, student_data=student_data)

@router.get(
    "/{student_id}",
    response_model=student_schema.StudentResponse,
    summary="Get a single student by ID"
)
def get_single_student(student_id: UUID, db: Session = Depends(get_db)):
    """
    Retrieves the details of a single student by their unique ID.
    """
    return student_service.get_student(db=db, student_id=student_id)

@router.get(
    "/",
    response_model=List[student_schema.StudentResponse],
    summary="Get a list of all students"
)
def get_all_students(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Retrieves a paginated list of all student records.
    """
    return student_service.get_students(db=db, skip=skip, limit=limit)

@router.put(
    "/{student_id}",
    response_model=student_schema.StudentResponse,
    summary="Update a student's information"
)
def update_existing_student(
    student_id: UUID,
    student_data: student_schema.StudentUpdate,
    db: Session = Depends(get_db)
):
    """
    Updates the information for an existing student.
    """
    return student_service.update_student(db=db, student_id=student_id, student_data=student_data)

@router.delete(
    "/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a student"
)
def delete_existing_student(student_id: UUID, db: Session = Depends(get_db)):
    """
    Deletes a student record from the database.
    """
    student_service.delete_student(db=db, student_id=student_id)
    return None # Return nothing on 204
