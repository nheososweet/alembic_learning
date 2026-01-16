# Alembic Learning Project

This project is a comprehensive School Management API built with FastAPI. It serves as a practical example for learning about database interactions with SQLAlchemy, database migrations with Alembic, and building robust APIs following modern best practices.

The project has been significantly refactored for clarity, maintainability, and professional structure.

## Key Features & Concepts Implemented

- **FastAPI Backend**: A modern, high-performance web framework for building APIs.
- **SQLAlchemy ORM**: The API interacts with the database entirely through the Object-Relational Mapper.
- **Alembic Migrations**: Full support for database schema migrations. You can change the models and generate new migration scripts automatically.
- **Pydantic Schemas**: Strict data validation, serialization, and documentation for all API endpoints.
- **CRUD Operations**: Complete Create, Read, Update, and Delete operations for all major entities.
- **Centralized Exception Handling**: A robust system that catches errors and returns standardized, detailed JSON error messages, making frontend integration easier.
- **Clean Project Structure**: The code is organized into logical modules (`core`, `api`, `models`, `schemas`, `services`) for better separation of concerns.
- **Dependency Injection**: FastAPI's dependency injection system is used to manage database sessions.

## Final Project Structure

```
.
├── alembic.ini
├── alembic/
├── app/
│   ├── api/
│   │   ├── dependencies.py
│   │   └── routers/
│   │       ├── classrooms.py
│   │       ├── schools.py
│   │       ├── scores.py
│   │       ├── students.py
│   │       ├── subjects.py
│   │       └── teachers.py
│   ├── core/
│   │   ├── database.py
│   │   └── exceptions.py
│   ├── models/
│   ├── schemas/
│   └── services/
├── main.py
├── requirements.txt
└── ...
```

---

## How to Set Up and Run the Project

### 1. Prerequisites
- Python 3.8+
- PostgreSQL database server

### 2. Environment Setup
- **Clone the repository.**
- **Create a virtual environment:**
  ```sh
  python -m venv venv
  source venv/bin/activate  # On Windows: venv\Scripts\activate
  ```
- **Install dependencies:**
  ```sh
  pip install -r requirements.txt
  ```
- **Create a `.env` file** in the project root. This file holds your database connection string.
  ```
  # .env
  DATABASE_URL=postgresql://postgres:123456@localhost/alembic_learning
  ```
  *(Replace with your actual PostgreSQL username, password, host, and database name.)*

### 3. Database Migration
This is a critical step to create all the tables in your database according to the SQLAlchemy models.

- **Generate a new migration script (if you change the models):**
  ```sh
  alembic revision --autogenerate -m "Your descriptive message here"
  ```
- **Apply the migration to the database:**
  ```sh
  alembic upgrade head
  ```
  This command will create all the tables defined in the `app/models/` directory.

### 4. Run the Application
- **Start the FastAPI server:**
  ```sh
  uvicorn main:app --reload
  ```
  The `--reload` flag makes the server restart automatically after code changes.
- **Access the API Documentation:**
  Once the server is running, open your browser and go to `http://127.0.0.1:8000/docs`. You will see the interactive Swagger UI documentation for all the API endpoints you've created.

---
This `README.md` provides a complete overview for another developer (or your future self) to understand, set up, and run the project easily.
