
class AppError(Exception):
	"""Base class for all application-specific exceptions."""
	

class NotFoundError(AppError):
	"""Exception raised when a requested resource is not found."""
	def __init__(self,resource: str,key: str )-> None:
		super().__init__(f"'{resource}' with key '{key}' not found.")


class ConflictError(AppError):
	"""Exception raised when a resource conflict occurs (e.g., duplicate entry)."""
	def __init__(self,resource: str,key: str )-> None:
		super().__init__(f"conflict with '{resource}' and key '{key}' already exists.")

class LLMUnavailableError(AppError):
	"""Exception raised when the LLM provider is unavailable."""

class UnauthorizedError(AppError):
	"""Exception raised when a caller is not logged in or the token is bad"""

class ForbiddenError(AppError):
	"""Exception raised when a caller is logged in but not allowed to do this"""