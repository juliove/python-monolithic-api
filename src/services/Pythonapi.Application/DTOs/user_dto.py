"""
DTOs (Data Transfer Objects) for User API operations.
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, EmailStr

from src.Core.Application.DTOs.base_dto import BaseDTO


class UserCreateDTO(BaseDTO):
    """DTO for creating new users."""
    name: str = Field(..., min_length=2, max_length=100, description="User first name")
    email: EmailStr = Field(..., max_length=255, description="User email address")
    password: str = Field(..., min_length=8, max_length=255, description="User password")
    identification: str = Field(..., max_length=50, description="User identification")
    last_name: str = Field(..., max_length=100, description="User last name")
    role_id: str = Field(..., description="Role UUID")
    
    # Override base fields - not needed for creation
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)


class UserResponseDTO(BaseDTO):
    """DTO for user responses."""
    identification: str = Field(..., description="User identification")
    name: str = Field(..., description="User first name")
    last_name: str = Field(..., description="User last name")
    email: EmailStr = Field(..., description="User email address")
    is_active: bool = Field(True, description="User active status")
    role_id: str = Field(..., description="User role ID")


class UserUpdateDTO(BaseDTO):
    """DTO for updating users."""
    name: Optional[str] = Field(None, min_length=2, max_length=100, description="User first name")
    last_name: Optional[str] = Field(None, max_length=100, description="User last name")
    email: Optional[EmailStr] = Field(None, max_length=255, description="User email address")
    is_active: Optional[bool] = Field(None, description="User active status")
    
    # Override base fields - not needed for update
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)


class UserLoginDTO(BaseDTO):
    """DTO for user login."""
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., description="User password")
    
    # Override base fields - not needed for login
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)


class UserTokenDTO(BaseDTO):
    """DTO for authentication tokens."""
    access_token: str = Field(..., description="JWT access token")
    refresh_token: str = Field(..., description="JWT refresh token")
    token_type: str = Field("bearer", description="Token type")
    expires_in: int = Field(3600, description="Token expiration time in seconds")
    
    # Override base fields - not needed for tokens
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)
