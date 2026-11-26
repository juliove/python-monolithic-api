"""
Base declarative for all authentication entities.
"""
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, UUID, DateTime, String, Boolean, Integer, ForeignKey
from datetime import datetime
from uuid import uuid4


class Base(DeclarativeBase):
    """Base declarative for all authentication entities."""
    pass
