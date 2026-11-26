"""
This api implements a typical workflow for roles.
"""
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import JSONResponse

from ...Pythonapi.Application.IServices.irole_service import IRoleService
from ...Pythonapi.Infrastructure.dependency_injection import get_container


router = APIRouter(prefix="/api/roles", tags=["roles"])


def get_role_service() -> IRoleService:
    """Dependency injection for role service."""
    from ...Pythonapi.Application.dependency_injection import ApplicationDependencyInjection
    container = get_container()
    return ApplicationDependencyInjection.get_role_service(container)


@router.get("/{role_id}", response_model=dict)
async def get_role(
    role_id: str,
    role_service: IRoleService = Depends(get_role_service)
):
    """
    Show Role information.
    
    This method is used to Show all Information about role.
    
    Args:
        role_id: The Role Id.
        role_service: Role service injection.
        
    Returns:
        Role model if successful.
        
    Raises:
        HTTPException: If role not found (404) or server error (500).
    """
    try:
        if not role_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Role ID is required"
            )
        
        role_uuid = UUID(role_id)
        role = await role_service.get(role_uuid)
        
        if not role:
            raise HTTPException(
                status_code=status.HTTP_204_NO_CONTENT,
                detail="Role not found"
            )
        
        return {
            "id": str(role.id),
            "name": role.name,
            "code": role.code,
            "is_active": role.is_active,
            "created_at": role.created_at.isoformat() if role.created_at else None,
            "created_by": role.created_by,
            "updated_at": role.updated_at.isoformat() if role.updated_at else None,
            "updated_by": role.updated_by
        }
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid Role ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/", response_model=dict)
async def get_roles_paginated(
    page_size: int = Query(10, ge=1, le=100),
    page_index: int = Query(0, ge=0),
    filter: Optional[str] = Query(None),
    is_active: Optional[bool] = Query(None),
    role_service: IRoleService = Depends(get_role_service)
):
    """
    Get roles by page with optional filtering.
    
    Args:
        page_size: Page size (1-100).
        page_index: Page index (0-based).
        filter: The filter to search.
        is_active: Filter by active status.
        role_service: Role service injection.
        
    Returns:
        Paginated list of roles.
    """
    try:
        roles = await role_service.get_paginated(page_size, page_index, filter or "", is_active)
        total_count = await role_service.get_total_count()
        
        return {
            "roles": [
                {
                    "id": str(role.id),
                    "name": role.name,
                    "code": role.code,
                    "is_active": role.is_active,
                    "created_at": role.created_at.isoformat() if role.created_at else None,
                    "created_by": role.created_by,
                    "updated_at": role.updated_at.isoformat() if role.updated_at else None,
                    "updated_by": role.updated_by
                }
                for role in roles
            ],
            "total_count": total_count,
            "page_size": page_size,
            "page_index": page_index,
            "total_pages": (total_count + page_size - 1) // page_size
        }
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.post("/", response_model=dict, status_code=status.HTTP_201_CREATED)
async def create_role(
    role_data: dict,
    role_service: IRoleService = Depends(get_role_service)
):
    """
    Create a new role.
    
    Args:
        role_data: Role data to create.
        role_service: Role service injection.
        
    Returns:
        Created role data.
        
    Raises:
        HTTPException: If validation fails or server error.
    """
    try:
        # Validate required fields
        required_fields = ["name", "code", "created_by"]
        for field in required_fields:
            if field not in role_data or not role_data[field]:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Field '{field}' is required"
                )
        
        # Create role model
        from ....Core.Application.Models.role_model import RoleModel
        role_model = RoleModel()
        role_model.name = role_data["name"]
        role_model.code = role_data["code"]
        role_model.is_active = role_data.get("is_active", True)
        role_model.created_by = role_data["created_by"]
        
        created_role = await role_service.insert(role_model)
        
        return {
            "id": str(created_role.id),
            "name": created_role.name,
            "code": created_role.code,
            "is_active": created_role.is_active,
            "created_at": created_role.created_at.isoformat() if created_role.created_at else None,
            "created_by": created_role.created_by,
            "updated_at": created_role.updated_at.isoformat() if created_role.updated_at else None,
            "updated_by": created_role.updated_by
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.put("/{role_id}", response_model=dict)
async def update_role(
    role_id: str,
    role_data: dict,
    role_service: IRoleService = Depends(get_role_service)
):
    """
    Update an existing role.
    
    Args:
        role_id: The Role Id.
        role_data: Role data to update.
        role_service: Role service injection.
        
    Returns:
        Updated role data.
    """
    try:
        if not role_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Role ID is required"
            )
        
        role_uuid = UUID(role_id)
        
        # Get existing role
        existing_role = await role_service.get(role_uuid)
        if not existing_role:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Role not found"
            )
        
        # Update fields
        if "name" in role_data and role_data["name"]:
            existing_role.name = role_data["name"]
        if "code" in role_data and role_data["code"]:
            existing_role.code = role_data["code"]
        if "is_active" in role_data:
            existing_role.is_active = role_data["is_active"]
        if "updated_by" in role_data:
            existing_role.updated_by = role_data["updated_by"]
        
        updated_role = await role_service.update(existing_role)
        
        return {
            "id": str(updated_role.id),
            "name": updated_role.name,
            "code": updated_role.code,
            "is_active": updated_role.is_active,
            "created_at": updated_role.created_at.isoformat() if updated_role.created_at else None,
            "created_by": updated_role.created_by,
            "updated_at": updated_role.updated_at.isoformat() if updated_role.updated_at else None,
            "updated_by": updated_role.updated_by
        }
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid Role ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.delete("/{role_id}", response_model=dict)
async def delete_role(
    role_id: str,
    role_service: IRoleService = Depends(get_role_service)
):
    """
    Delete a role.
    
    Args:
        role_id: The Role Id.
        role_service: Role service injection.
        
    Returns:
        Deletion result.
    """
    try:
        if not role_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Role ID is required"
            )
        
        role_uuid = UUID(role_id)
        success = await role_service.delete(role_uuid)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Role not found"
            )
        
        return {"message": "Role deleted successfully"}
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid Role ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
