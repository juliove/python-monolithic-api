"""
DTOs (Data Transfer Objects) for Role API operations.
"""
from typing import List, Optional
from pydantic import Field

from src.Core.Application.DTOs.base_dto import BaseDTO


class RoleCreateDTO(BaseDTO):
    """DTO for creating new roles."""
    name: str = Field(..., min_length=2, max_length=100, description="Role name")
    code: str = Field(..., min_length=2, max_length=50, description="Role code")
    description: Optional[str] = Field(None, max_length=500, description="Role description")
    
    # Override base fields - not needed for creation
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)


class RoleResponseDTO(BaseDTO):
    """DTO for role responses."""
    name: str = Field(..., description="Role name")
    code: str = Field(..., description="Role code")
    description: Optional[str] = Field(None, description="Role description")
    is_active: bool = Field(True, description="Role active status")


class RoleUpdateDTO(BaseDTO):
    """DTO for updating roles."""
    name: Optional[str] = Field(None, min_length=2, max_length=100, description="Role name")
    description: Optional[str] = Field(None, max_length=500, description="Role description")
    is_active: Optional[bool] = Field(None, description="Role active status")
    
    # Override base fields - not needed for update
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)


class RoleAssignDTO(BaseDTO):
    """DTO for assigning roles to users."""
    user_id: str = Field(..., description="User UUID")
    role_ids: List[str] = Field(..., description="List of role UUIDs")
    
    # Override base fields - not needed for assignment
    id: Optional[str] = Field(None, exclude=True)
    created_at: Optional[datetime] = Field(None, exclude=True)
    updated_at: Optional[datetime] = Field(None, exclude=True)
    created_by: Optional[str] = Field(None, exclude=True)
    updated_by: Optional[str] = Field(None, exclude=True)
