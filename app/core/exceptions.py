# /app/core/exceptions.py

class DetailedException(Exception):
    """
    Base class for custom exceptions.
    Allows for a unique error code and a detailed message.
    """
    def __init__(self, error_code: str, detail: str):
        self.error_code = error_code
        self.detail = detail
        super().__init__(detail)

# --- General Exceptions ---
class NotFoundException(DetailedException):
    def __init__(self, item_name: str, item_id: str):
        super().__init__(
            error_code=f"{item_name.upper()}_NOT_FOUND",
            detail=f"{item_name.capitalize()} with ID '{item_id}' not found."
        )

class AlreadyExistsException(DetailedException):
    def __init__(self, item_name: str, identifying_value: str):
        super().__init__(
            error_code=f"{item_name.upper()}_ALREADY_EXISTS",
            detail=f"{item_name.capitalize()} with value '{identifying_value}' already exists."
        )

class DeletionIntegrityError(DetailedException):
     def __init__(self, item_name: str, container_name: str):
        super().__init__(
            error_code=f"CANNOT_DELETE_{item_name.upper()}",
            detail=f"Cannot delete {item_name} because it is referenced by existing {container_name}."
        )

# --- Specific Application Exceptions ---
# You can add more specific ones if needed, but the general ones above cover most CRUD cases.
# For example:
# class InvalidCredentialsException(DetailedException):
#     def __init__(self):
#         super().__init__(
#             error_code="INVALID_CREDENTIALS",
#             detail="Invalid username or password."
#         )
