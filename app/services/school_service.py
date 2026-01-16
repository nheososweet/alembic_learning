from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import uuid

# Import models, schemas, and custom exceptions
from app.models import School
from app.schemas import school as school_schema
from app.core.exceptions import AlreadyExistsException, NotFoundException, DeletionIntegrityError

# --- 1. CREATE a new school ---
def create_school(db: Session, school_data: school_schema.SchoolCreate) -> School:
    """
    Creates a new school in the database.
    """
    if db.query(School).filter(School.name == school_data.name).first():
        raise AlreadyExistsException(item_name="School", identifying_value=school_data.name)

    new_school = School(**school_data.model_dump())
    db.add(new_school)
    db.commit()
    db.refresh(new_school)
    return new_school

# --- 2. READ a single school by ID ---
def get_school(db: Session, school_id: uuid.UUID) -> School:
    """
    Retrieves a single school by its ID.
    """
    school = db.query(School).filter(School.id == school_id).first()
    if not school:
        raise NotFoundException(item_name="School", item_id=str(school_id))
    return school

# --- 3. READ all schools with pagination ---
def get_schools(db: Session, skip: int = 0, limit: int = 100) -> list[School]:
    """
    Retrieves a list of schools with pagination.
    """
    return db.query(School).offset(skip).limit(limit).all()

# --- 4. UPDATE a school ---
def update_school(db: Session, school_id: uuid.UUID, school_data: school_schema.SchoolUpdate) -> School:
    """
    Updates a school's information.
    """
    school_to_update = get_school(db, school_id)
    update_data = school_data.model_dump(exclude_unset=True)

    if "name" in update_data and update_data["name"] != school_to_update.name:
        if db.query(School).filter(School.name == update_data["name"]).first():
            raise AlreadyExistsException(item_name="School", identifying_value=update_data["name"])
    
    for key, value in update_data.items():
        setattr(school_to_update, key, value)

    db.add(school_to_update)
    db.commit()
    db.refresh(school_to_update)
    return school_to_update

# --- 5. DELETE a school ---
def delete_school(db: Session, school_id: uuid.UUID) -> dict:
    """
    Deletes a school from the database.
    """
    school_to_delete = get_school(db, school_id)

    if school_to_delete.classrooms:
        raise DeletionIntegrityError(item_name="School", container_name="classrooms")

    db.delete(school_to_delete)
    db.commit()
    return {"message": "School deleted successfully"}