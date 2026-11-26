"""
DTOs (Data Transfer Objects) for Customer API operations.
"""
from datetime import datetime
from typing import Optional
from pydantic import Field, EmailStr

from src.Core.Application.DTOs.base_dto import BaseDTO


class CustomerCreateDTO(BaseDTO):
    """DTO for creating new customers."""
    identification: str = Field(..., min_length=5, max_length=50, description="Customer identification")
    name: str = Field(..., min_length=2, max_length=100, description="Customer first name")
    last_name: str = Field(..., min_length=2, max_length=100, description="Customer last name")
    email: EmailStr = Field(..., max_length=255, description="Customer email address")
    phone: Optional[str] = Field(None, max_length=20, description="Customer phone number")
    address: Optional[str] = Field(None, max_length=500, description="Customer address")
    
    # Override base fields - not needed for creation
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)


class CustomerResponseDTO(BaseDTO):
    """DTO for customer responses."""
    identification: str = Field(..., description="Customer identification")
    name: str = Field(..., description="Customer first name")
    last_name: str = Field(..., description="Customer last name")
    email: EmailStr = Field(..., description="Customer email address")
    phone: Optional[str] = Field(None, description="Customer phone number")
    address: Optional[str] = Field(None, description="Customer address")
    is_active: bool = Field(True, description="Customer active status")


class CustomerUpdateDTO(BaseDTO):
    """DTO for updating customers."""
    name: Optional[str] = Field(None, min_length=2, max_length=100, description="Customer first name")
    last_name: Optional[str] = Field(None, min_length=2, max_length=100, description="Customer last name")
    email: Optional[EmailStr] = Field(None, max_length=255, description="Customer email address")
    phone: Optional[str] = Field(None, max_length=20, description="Customer phone number")
    address: Optional[str] = Field(None, max_length=500, description="Customer address")
    is_active: Optional[bool] = Field(None, description="Customer active status")
    
    # Override base fields - not needed for update
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)
