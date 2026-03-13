"""FastAPI application entrypoint.

This module wires together:
- DB table creation (SQLAlchemy metadata)
- router registration (HTTP endpoints)
"""

from fastapi import FastAPI

from app.database import engine
from app.models import email_log
from app.routers.email_router import router

# Create DB tables (if missing) on startup/import.
# For larger projects you'd typically use migrations, but `create_all` keeps this demo simple.
email_log.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Automatic Email Service")

# Register API routes (currently: POST /send-email).
app.include_router(router)
