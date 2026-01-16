from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from app.api.dependencies import get_db
from app.services import score_service
from app.schemas import score as score_schema

router = APIRouter()

@router.post("/", response_model=score_schema.ScoreResponse, status_code=status.HTTP_201_CREATED, summary="Create a Score")
def create_score(score_data: score_schema.ScoreCreate, db: Session = Depends(get_db)):
    return score_service.create_score(db=db, score_data=score_data)

@router.get("/{score_id}", response_model=score_schema.ScoreDetailResponse, summary="Get a Score by ID")
def get_score(score_id: UUID, db: Session = Depends(get_db)):
    return score_service.get_score(db=db, score_id=score_id)

@router.get("/student/{student_id}", response_model=List[score_schema.ScoreDetailResponse], summary="Get All Scores for a Student")
def get_scores_for_student(student_id: UUID, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return score_service.get_scores_by_student(db=db, student_id=student_id, skip=skip, limit=limit)

@router.put("/{score_id}", response_model=score_schema.ScoreResponse, summary="Update a Score")
def update_score(score_id: UUID, score_data: score_schema.ScoreUpdate, db: Session = Depends(get_db)):
    return score_service.update_score(db=db, score_id=score_id, score_data=score_data)

@router.delete("/{score_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a Score")
def delete_score(score_id: UUID, db: Session = Depends(get_db)):
    score_service.delete_score(db=db, score_id=score_id)
    return None
