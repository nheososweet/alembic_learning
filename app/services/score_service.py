from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import IntegrityError
import uuid

# Import models, schemas, and custom exceptions
from app.models import Score, Student, Subject
from app.schemas import score as score_schema
from app.core.exceptions import NotFoundException, AlreadyExistsException

# --- 1. CREATE a new score ---
def create_score(db: Session, score_data: score_schema.ScoreCreate) -> Score:
    """
    Creates a new score in the database.
    """
    # Validations
    if not db.query(Student).filter(Student.id == score_data.student_id).first():
        raise NotFoundException(item_name="Student", item_id=str(score_data.student_id))

    if not db.query(Subject).filter(Subject.id == score_data.subject_id).first():
        raise NotFoundException(item_name="Subject", item_id=str(score_data.subject_id))
        
    if db.query(Score).filter(
        Score.student_id == score_data.student_id,
        Score.subject_id == score_data.subject_id
    ).first():
        raise AlreadyExistsException(item_name="Score", identifying_value=f"student {score_data.student_id} and subject {score_data.subject_id}")

    new_score = Score(**score_data.model_dump())
    db.add(new_score)
    db.commit()
    db.refresh(new_score)
    return new_score

# --- 2. READ a single score by ID ---
def get_score(db: Session, score_id: uuid.UUID) -> Score:
    """
    Retrieves a single score by its ID, with student and subject info.
    """
    score = db.query(Score).options(
        joinedload(Score.student), 
        joinedload(Score.subject)
    ).filter(Score.id == score_id).first()
    
    if not score:
        raise NotFoundException(item_name="Score", item_id=str(score_id))
    return score

# --- 3. READ all scores for a specific student ---
def get_scores_by_student(db: Session, student_id: uuid.UUID, skip: int = 0, limit: int = 100) -> list[Score]:
    """
    Retrieves all scores for a given student with pagination.
    """
    if not db.query(Student).filter(Student.id == student_id).first():
        raise NotFoundException(item_name="Student", item_id=str(student_id))

    scores = db.query(Score).options(
        joinedload(Score.subject)
    ).filter(Score.student_id == student_id).offset(skip).limit(limit).all()
    
    return scores

# --- 4. UPDATE a score ---
def update_score(db: Session, score_id: uuid.UUID, score_data: score_schema.ScoreUpdate) -> Score:
    """
    Updates a score's information.
    """
    score_to_update = db.query(Score).filter(Score.id == score_id).first()
    if not score_to_update:
        raise NotFoundException(item_name="Score", item_id=str(score_id))

    update_data = score_data.model_dump(exclude_unset=True)
    
    for key, value in update_data.items():
        setattr(score_to_update, key, value)

    db.add(score_to_update)
    db.commit()
    db.refresh(score_to_update)
    return score_to_update

# --- 5. DELETE a score ---
def delete_score(db: Session, score_id: uuid.UUID) -> dict:
    """
    Deletes a score from the database.
    """
    score_to_delete = db.query(Score).filter(Score.id == score_id).first()
    if not score_to_delete:
        raise NotFoundException(item_name="Score", item_id=str(score_id))

    db.delete(score_to_delete)
    db.commit()
    return {"message": "Score deleted successfully"}