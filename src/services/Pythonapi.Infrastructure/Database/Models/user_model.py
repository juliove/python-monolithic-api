"""
Database Models for User persistence.
"""
from datetime import datetime
from typing import Optional
from sqlalchemy import Column, String, Boolean, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID as PostgreSQLUUID
from sqlalchemy.orm import relationship
from uuid import uuid4

from src.Core.Domain.authentication_entities.user import User
from src.services.Pythonapi.Infrastructure.Database.Models.base import Base


class UserModel(Base):
    """Database model for User persistence."""
    __tablename__ = "users"
    
    id = Column(PostgreSQLUUID(as_uuid=True), primary_key=True, default=uuid4)
    identification = Column(String(50), nullable=False, unique=True)
    name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    birth_date = Column(DateTime, nullable=True)
    user_name = Column(String(100), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    avatar = Column(Text, nullable=True)
    refresh_token = Column(String(255), nullable=True)
    role_id = Column(PostgreSQLUUID(as_uuid=True), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(100), nullable=True)
    updated_by = Column(String(100), nullable=True)
    
    # Relationships
    role = relationship("RoleModel", back_populates="users")
    
    @staticmethod
    def from_domain(user: User) -> 'UserModel':
        """Convert domain entity to database model."""
        model = UserModel()
        model.id = user.id
        model.identification = user.identification
        model.name = user.name
        model.last_name = user.last_name
        model.birth_date = user.birth_date
        model.user_name = user.user_name
        model.email = user.email
        model.password_hash = user.password_hash
        model.is_active = user.is_active
        model.avatar = user.avatar
        model.refresh_token = user.refresh_token
        model.role_id = user.role_id
        model.created_at = user.created_at
        model.updated_at = user.updated_at
        model.created_by = user.created_by
        model.updated_by = user.updated_by
        return model
    
    def to_domain(self) -> User:
        """Convert database model to domain entity."""
        user = User(self.id)
        user.identification = self.identification
        user.name = self.name
        user.last_name = self.last_name
        user.birth_date = self.birth_date
        user.user_name = self.user_name
        user.email = self.email
        user.password_hash = self.password_hash
        user.is_active = self.is_active
        user.avatar = self.avatar
        user.refresh_token = self.refresh_token
        user.role_id = self.role_id
        user.created_at = self.created_at
        user.updated_at = self.updated_at
        user.created_by = self.created_by
        user.updated_by = self.updated_by
        return user
