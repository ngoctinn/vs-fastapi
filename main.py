"""Project entrypoint - delegates to the application package.

Keep this file lightweight so tools like `uvicorn main:app --reload` keep working.
"""

from app.main import app  # exported FastAPI instance


__all__ = ["app"]