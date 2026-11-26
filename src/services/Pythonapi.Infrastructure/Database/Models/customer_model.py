"""
Database Models for Customer persistence.
"""
from datetime import datetime
from typing import Optional
from sqlalchemy import Column, String, Boolean, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID as PostgreSQLUUID
from uuid import uuid4

from src.Core.Domain.authentication_entities.customer import Customer
from src.services.Pythonapi.Infrastructure.Database.Models.base import Base


class CustomerModel(Base):
    """Database model for Customer persistence."""
    __tablename__ = "customers"
    
    id = Column(PostgreSQLUUID(as_uuid=True), primary_key=True, default=uuid4)
    identification = Column(String(50), nullable=False, unique=True)
    name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    phone = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = Column(String(100), nullable=True)
    updated_by = Column(String(100), nullable=True)
    
    @staticmethod
    def from_domain(customer: Customer) -> 'CustomerModel':
        """Convert domain entity to database model."""
        model = CustomerModel()
        model.id = customer.id
        model.identification = customer.identification
        model.name = customer.name
        model.last_name = customer.last_name
        model.email = customer.email
        model.phone = customer.phone
        model.address = customer.address
        model.is_active = customer.is_active
        model.created_at = customer.created_at
        model.updated_at = customer.updated_at
        model.created_by = customer.created_by
        model.updated_by = customer.updated_by
        return model
    
    def to_domain(self) -> Customer:
        """Convert database model to domain entity."""
        customer = Customer(self.id)
        customer.identification = self.identification
        customer.name = self.name
        customer.last_name = self.last_name
        customer.email = self.email
        customer.phone = self.phone
        customer.address = self.address
        customer.is_active = self.is_active
        customer.created_at = self.created_at
        customer.updated_at = self.updated_at
        customer.created_by = self.created_by
        customer.updated_by = self.updated_by
        return customer
