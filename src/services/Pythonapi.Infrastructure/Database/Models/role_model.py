"""
Database Models for Role persistence.
"""
from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, String, Boolean, DateTime, Table
from sqlalchemy.dialects.postgresql import UUID as PostgreSQLUUID
from sqlalchemy.orm import relationship
from uuid import uuid4

from src.Core.Domain.authentication_entities.role import Role
from src.services.Pythonapi.Infrastructure.Database.Models.base import Base


# Association table for many-to-many relationship between roles and users
user_roles = Table(
    'user_roles',
    Base.metadata,
    Column('user_id', PostgreSQLUUID(as_uuid=True), ForeignKey('users.id'), primary_key=True),
    Column('role_id', PostgreSQLUUID(as_uuid=True), ForeignKey('roles.id'), primary_key=True)
)


class RoleModel(Base):
    """Database model for Role persistence."""
    __tablename__ = "roles"
    
    id = Column(PostgreSQLUUID(as_uuid=True), primary_key=True, default=uuid4)
    name = Column(String(100), nullable=False, unique=True)
    code = Column(String(50), nullable=False)
    description = Column(String(500), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(100), nullable=True)
    updated_by = Column(String(100), nullable=True)
    
    # Relationships
    users = relationship("UserModel", secondary=user_roles, back_populates="roles")
    
    @staticmethod
    def from_domain(role: Role) -> 'RoleModel':
        """Convert domain entity to database model."""
        model = RoleModel()
        model.id = role.id
        model.name = role.name
        model.code = role.code
        model.description = role.description
        model.is_active = role.is_active
        model.created_at = role.created_at
        model.updated_at = role.updated_at
        model.created_by = role.created_by
        model.updated_by = role.updated_by
        return model
    
    def to_domain(self) -> Role:
        """Convert database model to domain entity."""
        role = Role(self.id)
        role.name = self.name
        role.code = self.code
        role.description = self.description
        role.is_active = self.is_active
        role.created_at = self.created_at
        role.updated_at = self.updated_at
        role.created_by = self.created_by
        role.updated_by = self.updated_by
        return role
