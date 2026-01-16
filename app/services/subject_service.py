from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import uuid

# Import models, schemas, and custom exceptions
from app.models import Subject
from app.schemas import subject as subject_schema
from app.core.exceptions import AlreadyExistsException, NotFoundException, DeletionIntegrityError

# --- 1. CREATE a new subject ---
def create_subject(db: Session, subject_data: subject_schema.SubjectCreate) -> Subject:
    """
    Creates a new subject in the database.
    """
    if db.query(Subject).filter(Subject.subject_name == subject_data.subject_name).first():
        raise AlreadyExistsException(item_name="Subject", identifying_value=subject_data.subject_name)

    new_subject = Subject(**subject_data.model_dump())
    db.add(new_subject)
    db.commit()
    db.refresh(new_subject)
    return new_subject

# --- 2. READ a single subject by ID ---
def get_subject(db: Session, subject_id: uuid.UUID) -> Subject:
    """
    Retrieves a single subject by their ID.
    """
    subject = db.query(Subject).filter(Subject.id == subject_id).first()
    if not subject:
        raise NotFoundException(item_name="Subject", item_id=str(subject_id))
    return subject

# --- 3. READ all subjects with pagination ---
def get_subjects(db: Session, skip: int = 0, limit: int = 100) -> list[Subject]:
    """
    Retrieves a list of subjects with pagination.
    """
    return db.query(Subject).filter(Subject.is_active == True).offset(skip).limit(limit).all()

# --- 4. UPDATE a subject ---
def update_subject(db: Session, subject_id: uuid.UUID, subject_data: subject_schema.SubjectUpdate) -> Subject:
    """
    Updates a subject's information.
    """
    subject_to_update = get_subject(db, subject_id)
    update_data = subject_data.model_dump(exclude_unset=True)

    if "subject_name" in update_data and update_data["subject_name"] != subject_to_update.subject_name:
        if db.query(Subject).filter(Subject.subject_name == update_data["subject_name"]).first():
            raise AlreadyExistsException(item_name="Subject", identifying_value=update_data["subject_name"])
    
    for key, value in update_data.items():
        setattr(subject_to_update, key, value)

    db.add(subject_to_update)
    db.commit()
    db.refresh(subject_to_update)
    return subject_to_update

# --- 5. DELETE a subject ---
def delete_subject(db: Session, subject_id: uuid.UUID) -> dict:
    """
    Deletes a subject from the database.
    """
    subject_to_delete = get_subject(db, subject_id)
    try:
        db.delete(subject_to_delete)
        db.commit()
        return {"message": "Subject deleted successfully"}
    except IntegrityError:
        db.rollback()
        raise DeletionIntegrityError(item_name="Subject", container_name="scores")