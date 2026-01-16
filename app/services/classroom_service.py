from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import uuid

# Import models, schemas, and custom exceptions
from app.models import ClassRoom, Teacher, School
from app.schemas import classroom as classroom_schema
from app.core.exceptions import AlreadyExistsException, NotFoundException, DeletionIntegrityError

# --- 1. CREATE a new classroom ---
def create_classroom(db: Session, classroom_data: classroom_schema.ClassRoomCreate) -> ClassRoom:
    """
    Creates a new classroom in the database.
    """
    if db.query(ClassRoom).filter(ClassRoom.class_name == classroom_data.class_name).first():
        raise AlreadyExistsException(item_name="ClassRoom", identifying_value=classroom_data.class_name)

    # Validations
    if classroom_data.teacher_id:
        if not db.query(Teacher).filter(Teacher.id == classroom_data.teacher_id).first():
            raise NotFoundException(item_name="Teacher", item_id=str(classroom_data.teacher_id))
    
    # This assumes school_id is now required in the schema/model. If it's optional, add a check.
    if not db.query(School).filter(School.id == classroom_data.school_id).first():
        raise NotFoundException(item_name="School", item_id=str(classroom_data.school_id))

    new_classroom = ClassRoom(**classroom_data.model_dump())
    db.add(new_classroom)
    db.commit()
    db.refresh(new_classroom)
    return new_classroom

# --- 2. READ a single classroom by ID ---
def get_classroom(db: Session, classroom_id: uuid.UUID) -> ClassRoom:
    """
    Retrieves a single classroom by their ID.
    """
    classroom = db.query(ClassRoom).filter(ClassRoom.id == classroom_id).first()
    if not classroom:
        raise NotFoundException(item_name="ClassRoom", item_id=str(classroom_id))
    return classroom

# --- 3. READ all classrooms with pagination ---
def get_classrooms(db: Session, skip: int = 0, limit: int = 100) -> list[ClassRoom]:
    """
    Retrieves a list of classrooms with pagination.
    """
    return db.query(ClassRoom).filter(ClassRoom.is_active == True).offset(skip).limit(limit).all()

# --- 4. UPDATE a classroom ---
def update_classroom(db: Session, classroom_id: uuid.UUID, classroom_data: classroom_schema.ClassRoomUpdate) -> ClassRoom:
    """
    Updates a classroom's information.
    """
    classroom_to_update = get_classroom(db, classroom_id)
    update_data = classroom_data.model_dump(exclude_unset=True)

    if "class_name" in update_data and update_data["class_name"] != classroom_to_update.class_name:
        if db.query(ClassRoom).filter(ClassRoom.class_name == update_data["class_name"]).first():
            raise AlreadyExistsException(item_name="ClassRoom", identifying_value=update_data["class_name"])
    
    if "teacher_id" in update_data and update_data["teacher_id"] is not None:
        if not db.query(Teacher).filter(Teacher.id == update_data["teacher_id"]).first():
            raise NotFoundException(item_name="Teacher", item_id=str(update_data["teacher_id"]))

    for key, value in update_data.items():
        setattr(classroom_to_update, key, value)

    db.add(classroom_to_update)
    db.commit()
    db.refresh(classroom_to_update)
    return classroom_to_update

# --- 5. DELETE a classroom ---
def delete_classroom(db: Session, classroom_id: uuid.UUID) -> dict:
    """
    Deletes a classroom from the database.
    """
    classroom_to_delete = get_classroom(db, classroom_id)
    
    if classroom_to_delete.students:
        raise DeletionIntegrityError(item_name="ClassRoom", container_name="students")

    db.delete(classroom_to_delete)
    db.commit()
    return {"message": "ClassRoom deleted successfully"}