from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException
from app.core.exceptions import DetailedException

# Create the FastAPI app instance
app = FastAPI(
    title="School Management API",
    description="An API for managing students, teachers, classes, and schools.",
    version="1.0.0"
)

# --- Centralized Exception Handlers ---

@app.exception_handler(DetailedException)
async def handle_custom_detailed_exceptions(request: Request, exc: DetailedException):
    """
    Catches our custom, detailed exceptions and formats them into a
    standard JSON response.
    """
    return JSONResponse(
        status_code=400, # Bad Request is a common default for logical errors
        content={
            "success": False,
            "error_code": exc.error_code,
            "message": exc.detail
        }
    )

@app.exception_handler(HTTPException)
async def handle_fastapi_http_exceptions(request: Request, exc: HTTPException):
    """
    Catches FastAPI's own HTTPException (often used for validation errors)
    and formats it into our standard response structure.
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error_code": "HTTP_EXCEPTION",
            "message": exc.detail
        }
    )

@app.exception_handler(Exception)
async def handle_generic_exceptions(request: Request, exc: Exception):
    """
    This is a fallback handler for any unexpected error.
    It prevents leaking stack traces to the client and provides a
    standard 500 error response.
    """
    # In a production environment, you would log the exception `exc` here.
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error_code": "INTERNAL_SERVER_ERROR",
            "message": "An unexpected internal server error occurred."
        }
    )

# --- API Routers ---
from app.api.routers import students, teachers, schools, classrooms, subjects, scores

app.include_router(students.router, prefix="/api/v1/students", tags=["Students"])
app.include_router(teachers.router, prefix="/api/v1/teachers", tags=["Teachers"])
app.include_router(schools.router, prefix="/api/v1/schools", tags=["Schools"])
app.include_router(classrooms.router, prefix="/api/v1/classrooms", tags=["Classrooms"])
app.include_router(subjects.router, prefix="/api/v1/subjects", tags=["Subjects"])
app.include_router(scores.router, prefix="/api/v1/scores", tags=["Scores"])

@app.get("/", tags=["Root"])
async def read_root():
    """A welcome message to verify the API is running."""
    return {"message": "Welcome to the School Management API!"}

# To run this app:
# uvicorn main:app --reload
