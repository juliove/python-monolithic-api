"""
Base SQLAlchemy database context class that provides audit trail functionality for authentication and entity tracking.
Extends SQLAlchemy declarative base to manage users, roles, and claims with comprehensive audit trail support.
"""
import os
from datetime import datetime
from typing import Optional, List
from uuid import UUID

from sqlalchemy import create_engine, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session, scoped_session
from sqlalchemy.pool import StaticPool
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

from ...Core.Domain.authentication_entities.user import User
from ...Core.Domain.authentication_entities.role import Role
from ...Core.Domain.entities.base_entity import BaseEntity


class Auditable:
    """
    Base SQLAlchemy database context class that provides audit trail functionality.
    """
    
    def __init__(self, session: Session = None, current_user_id: UUID = None):
        """
        Initialize auditable context.
        
        Args:
            session: Database session
            current_user_id: Current authenticated user ID
        """
        self._session = session
        self._current_user_id = current_user_id
    
    def get_current_user_id(self) -> Optional[UUID]:
        """
        Gets the current authenticated user identifier.
        
        Returns:
            The current user identifier if authenticated; otherwise, None.
        """
        return self._current_user_id
    
    def audit_entities(self):
        """
        Adds audit trail properties to entities during save operation.
        Sets CreatedBy and CreatedAt for new entities, UpdatedBy and UpdatedAt for modified entities.
        
        Raises:
            ValueError: If entity modification is attempted without authentication.
        """
        if not self._session:
            return
        
        # Get all entities that are being tracked
        for instance in self._session.dirty:
            if isinstance(instance, BaseEntity):
                if self._current_user_id:
                    instance.updated_by = str(self._current_user_id)
                    instance.updated_at = datetime.utcnow()
                else:
                    raise ValueError(f"The entity {instance.__class__.__name__} does not meet the authentication requirements.")
        
        for instance in self._session.new:
            if isinstance(instance, BaseEntity):
                if self._current_user_id:
                    instance.created_by = str(self._current_user_id)
                    instance.created_at = datetime.utcnow()
                else:
                    raise ValueError(f"The entity {instance.__class__.__name__} does not meet the authentication requirements.")
    
    async def save_changes(self) -> int:
        """
        Saves all changes made to database context asynchronously.
        Automatically audits entities by setting creation and modification metadata.
        
        Returns:
            The number of state entries written to database.
            
        Raises:
            IntegrityError: When a database constraint violation occurs.
            SQLAlchemyError: When other database errors occur.
        """
        try:
            self.audit_entities()
            self._session.commit()
            return len(self._session.new) + len(self._session.dirty)
        except IntegrityError as ex:
            self._session.rollback()
            # Handle duplicate key errors
            if "UNIQUE" in str(ex.orig).upper():
                duplicate_field = self._extract_duplicate_field(str(ex.orig))
                raise ValueError(f"DuplicateException{duplicate_field}")
            elif "DELETE" in str(ex.orig).upper():
                raise ValueError("DeleteException")
            raise
        except SQLAlchemyError as ex:
            self._session.rollback()
            raise
    
    def _extract_duplicate_field(self, message: str) -> str:
        """
        Extracts the duplicated field name from a database unique index violation message.
        
        Args:
            message: The exception message containing index name.
            
        Returns:
            The field name if it can be parsed, otherwise empty string.
        """
        try:
            ix_start = message.find("IX")
            if ix_start < 0:
                return ""
            
            end_marker = message.find(".", ix_start)
            if end_marker < 0:
                return ""
            
            index_name = message[ix_start:end_marker]
            parts = index_name.split('_')
            return parts[2] if len(parts) >= 3 else index_name
        except:
            return ""


# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./mylighterp.db")

# Create engine
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
        echo=True
    )
else:
    engine = create_engine(DATABASE_URL, echo=True)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create scoped session for thread safety
ScopedSession = scoped_session(SessionLocal)

# Create base class for models
Base = declarative_base()


def get_db_session():
    """
    Dependency function to get database session.
    
    Yields:
        Database session
    """
    db = ScopedSession()
    try:
        yield db
    finally:
        ScopedSession.remove()


def create_tables():
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)


def drop_tables():
    """Drop all database tables."""
    Base.metadata.drop_all(bind=engine)
