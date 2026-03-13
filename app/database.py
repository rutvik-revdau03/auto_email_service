"""Database setup (SQLAlchemy).

This module provides:
- `engine`: SQLAlchemy engine pointing to the MySQL database
- `SessionLocal`: session factory used for DB operations
- `Base`: declarative base used by model definitions
"""

from urllib.parse import quote_plus

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config import MYSQL_DB, MYSQL_HOST, MYSQL_PASSWORD, MYSQL_PORT, MYSQL_USER

# MySQL passwords can contain special characters, so we URL-encode it.
encoded_password = quote_plus(MYSQL_PASSWORD or "")

DATABASE_URL = (
    f"mysql+mysqlconnector://{MYSQL_USER}:{encoded_password}"
    f"@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DB}"
)

engine = create_engine(DATABASE_URL)

# Default session factory. Each request/operation should create its own session instance.
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()