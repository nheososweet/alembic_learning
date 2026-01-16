from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import uuid

# Import models, schemas, and custom exceptions
from app.models import Student, ClassRoom
from app.schemas import student as student_schema
from app.core.exceptions import NotFoundException, AlreadyExistsException

# A simple password hashing function (for demonstration purposes)
# In a real application, use a library like passlib
def hash_password(password: str) -> str:
    return password + "_hashed"

# --- 1. CREATE a new student ---
def create_student(db: Session, student_data: student_schema.StudentCreate) -> Student:
    """
    Creates a new student in the database.
    Raises:
        AlreadyExistsException: If a student with the same email already exists.
        NotFoundException: If the specified classroom does not exist.
    """
    # Check if email already exists
    if db.query(Student).filter(Student.email == student_data.email).first():
        raise AlreadyExistsException(item_name="Student", identifying_value=student_data.email)

    # Check if the classroom exists (if class_id is provided)
    if student_data.class_id:
        if not db.query(ClassRoom).filter(ClassRoom.id == student_data.class_id).first():
            raise NotFoundException(item_name="ClassRoom", item_id=str(student_data.class_id))

    # Hash the password and create the model instance
    hashed_pw = hash_password(student_data.password)
    student_dict = student_data.model_dump(exclude={"password"})
    new_student = Student(**student_dict, password_hash=hashed_pw)

    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


# --- 2. READ a single student by ID ---
def get_student(db: Session, student_id: uuid.UUID) -> Student:
    """
    Retrieves a single student by their ID.
    Raises:
        NotFoundException: If the student with the given ID does not exist.
    """
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise NotFoundException(item_name="Student", item_id=str(student_id))
    return student

# --- 3. READ all students with pagination ---
def get_students(db: Session, skip: int = 0, limit: int = 100) -> list[Student]:
    """
    Retrieves a list of students with pagination.
    """
    return db.query(Student).offset(skip).limit(limit).all()

# --- 4. UPDATE a student ---
def update_student(db: Session, student_id: uuid.UUID, student_data: student_schema.StudentUpdate) -> Student:
    """
    Updates a student's information.
    Raises:
        NotFoundException: If the student or a specified classroom does not exist.
    """
    student_to_update = get_student(db, student_id) # Reuse get_student for not-found check

    update_data = student_data.model_dump(exclude_unset=True)
    
    # Check if the new classroom exists (if provided)
    if "class_id" in update_data and update_data["class_id"] is not None:
         if not db.query(ClassRoom).filter(ClassRoom.id == update_data["class_id"]).first():
            raise NotFoundException(item_name="ClassRoom", item_id=str(update_data["class_id"]))

    # Update the model fields
    for key, value in update_data.items():
        setattr(student_to_update, key, value)

    db.add(student_to_update)
    db.commit()
    db.refresh(student_to_update)
    return student_to_update

# --- 5. DELETE a student ---
def delete_student(db: Session, student_id: uuid.UUID) -> dict:
    """
    Deletes a student from the database.
    Raises:
        NotFoundException: If the student with the given ID does not exist.
    """
    student_to_delete = get_student(db, student_id) # Reuse get_student for not-found check

    db.delete(student_to_delete)
    db.commit()
    return {"message": "Student deleted successfully"}