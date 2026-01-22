from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# -------------------------------
# Database URL
# -------------------------------
# Use environment variable if available, else fallback to local PostgreSQL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/iotdb"
)

# -------------------------------
# SQLAlchemy Engine
# -------------------------------
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Optional: print SQL queries to console for debugging
    future=True  # Use SQLAlchemy 2.0 style
)

# -------------------------------
# Session Local
# -------------------------------
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# -------------------------------
# Base class for models
# -------------------------------
Base = declarative_base()
