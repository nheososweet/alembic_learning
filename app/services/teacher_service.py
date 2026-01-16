from sqlalchemy.orm import Session
from fastapi import HTTPException
import uuid

from app.core.exceptions import AlreadyExistsException, NotFoundException

# A simple password hashing function (for demonstration purposes)
# In a real application, use a library like passlib
def hash_password(password: str) -> str:
    return password + "_hashed"

# --- 1. CREATE a new teacher ---
def create_teacher(db: Session, teacher_data: teacher_schema.TeacherCreate) -> Teacher:
    """
    Creates a new teacher in the database.
    """
    # Check if email already exists
    if db.query(Teacher).filter(Teacher.email == teacher_data.email).first():
        raise AlreadyExistsException(item_name="Teacher", identifying_value=teacher_data.email)

    # Hash the password
    hashed_pw = hash_password(teacher_data.password)

    # Create a new Teacher model instance
    teacher_dict = teacher_data.model_dump(exclude={"password"})
    new_teacher = Teacher(
        **teacher_dict,
        password_hash=hashed_pw
    )

    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)
    return new_teacher

# --- 2. READ a single teacher by ID ---
def get_teacher(db: Session, teacher_id: uuid.UUID) -> Teacher:
    """
    Retrieves a single teacher by their ID.
    """
    teacher = db.query(Teacher).filter(Teacher.id == teacher_id).first()
    if not teacher:
        raise NotFoundException(item_name="Teacher", item_id=str(teacher_id))
    return teacher

# --- 3. READ all teachers with pagination ---
def get_teachers(db: Session, skip: int = 0, limit: int = 100) -> list[Teacher]:
    """
    Retrieves a list of teachers with pagination.
    """
    return db.query(Teacher).offset(skip).limit(limit).all()

# --- 4. UPDATE a teacher ---
def update_teacher(db: Session, teacher_id: uuid.UUID, teacher_data: teacher_schema.TeacherUpdate) -> Teacher:
    """
    Updates a teacher's information.
    """
    teacher_to_update = get_teacher(db, teacher_id) # Reuse get_teacher to handle not found case

    # Get the update data, excluding unset fields
    update_data = teacher_data.model_dump(exclude_unset=True)
    
    # Update the model fields
    for key, value in update_data.items():
        setattr(teacher_to_update, key, value)

    db.add(teacher_to_update)
    db.commit()
    db.refresh(teacher_to_update)
    return teacher_to_update

# --- 5. DELETE a teacher ---
def delete_teacher(db: Session, teacher_id: uuid.UUID) -> dict:
    """
    Deletes a teacher from the database.
    """
    teacher_to_delete = get_teacher(db, teacher_id) # Reuse get_teacher to handle not found case

    db.delete(teacher_to_delete)
    db.commit()
    return {"message": "Teacher deleted successfully"}
