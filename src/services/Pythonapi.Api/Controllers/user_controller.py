"""
This api implements a typical workflow for users.
"""
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import JSONResponse

from ...Pythonapi.Application.IServices.iuser_bo_service import IUserBOService
from ...Pythonapi.Infrastructure.dependency_injection import get_container


router = APIRouter(prefix="/api/users", tags=["users"])


def get_user_service() -> IUserBOService:
    """Dependency injection for user service."""
    from ...Pythonapi.Application.dependency_injection import ApplicationDependencyInjection
    container = get_container()
    return ApplicationDependencyInjection.get_user_service(container)


@router.get("/{user_id}", response_model=dict)
async def get_user(
    user_id: str,
    user_service: IUserBOService = Depends(get_user_service)
):
    """
    Show User information.
    
    This method is used to Show all Information about user.
    
    Args:
        user_id: The User Id.
        user_service: User service injection.
        
    Returns:
        User model if successful.
        
    Raises:
        HTTPException: If user not found (404) or server error (500).
    """
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User ID is required"
            )
        
        user_uuid = UUID(user_id)
        user = await user_service.get(user_uuid)
        
        if not user:
            raise HTTPException(
                status_code=status.HTTP_204_NO_CONTENT,
                detail="User not found"
            )
        
        return {
            "id": str(user.id),
            "identification": user.identification,
            "name": user.name,
            "last_name": user.last_name,
            "birth_date": user.birth_date.isoformat() if user.birth_date else None,
            "user_name": user.user_name,
            "email": user.email,
            "is_active": user.is_active,
            "avatar": user.avatar,
            "role_id": str(user.role_id) if user.role_id else None,
            "created_at": user.created_at.isoformat() if user.created_at else None,
            "created_by": user.created_by,
            "updated_at": user.updated_at.isoformat() if user.updated_at else None,
            "updated_by": user.updated_by
        }
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid User ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/", response_model=dict)
async def get_users_paginated(
    page_size: int = Query(10, ge=1, le=100),
    page_index: int = Query(0, ge=0),
    filter: Optional[str] = Query(None),
    role: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    user_service: IUserBOService = Depends(get_user_service)
):
    """
    Get users by page with optional filtering.
    
    Args:
        page_size: Page size (1-100).
        page_index: Page index (0-based).
        filter: The filter to search.
        role: Filter by role.
        status: Filter by status.
        user_service: User service injection.
        
    Returns:
        Paginated list of users.
    """
    try:
        users = await user_service.get_paginated(page_size, page_index, filter or "", role or "", status or "")
        total_count = await user_service.get_total_count()
        
        return {
            "users": [
                {
                    "id": str(user.id),
                    "identification": user.identification,
                    "name": user.name,
                    "last_name": user.last_name,
                    "birth_date": user.birth_date.isoformat() if user.birth_date else None,
                    "user_name": user.user_name,
                    "email": user.email,
                    "is_active": user.is_active,
                    "avatar": user.avatar,
                    "role_id": str(user.role_id) if user.role_id else None,
                    "created_at": user.created_at.isoformat() if user.created_at else None,
                    "created_by": user.created_by,
                    "updated_at": user.updated_at.isoformat() if user.updated_at else None,
                    "updated_by": user.updated_by
                }
                for user in users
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
async def create_user(
    user_data: dict,
    user_service: IUserBOService = Depends(get_user_service)
):
    """
    Create a new user.
    
    Args:
        user_data: User data to create.
        user_service: User service injection.
        
    Returns:
        Created user data.
        
    Raises:
        HTTPException: If validation fails or server error.
    """
    try:
        # Validate required fields
        required_fields = ["identification", "name", "last_name", "user_name", "email", "created_by"]
        for field in required_fields:
            if field not in user_data or not user_data[field]:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Field '{field}' is required"
                )
        
        # Create user model
        from ....Core.Application.Models.user_bo_model import UserBOModel
        user_model = UserBOModel()
        user_model.identification = user_data["identification"]
        user_model.name = user_data["name"]
        user_model.last_name = user_data["last_name"]
        user_model.user_name = user_data["user_name"]
        user_model.email = user_data["email"]
        user_model.is_active = user_data.get("is_active", True)
        user_model.created_by = user_data["created_by"]
        
        created_user = await user_service.insert(user_model)
        
        return {
            "id": str(created_user.id),
            "identification": created_user.identification,
            "name": created_user.name,
            "last_name": created_user.last_name,
            "birth_date": created_user.birth_date.isoformat() if created_user.birth_date else None,
            "user_name": created_user.user_name,
            "email": created_user.email,
            "is_active": created_user.is_active,
            "avatar": created_user.avatar,
            "role_id": str(created_user.role_id) if created_user.role_id else None,
            "created_at": created_user.created_at.isoformat() if created_user.created_at else None,
            "created_by": created_user.created_by,
            "updated_at": created_user.updated_at.isoformat() if created_user.updated_at else None,
            "updated_by": created_user.updated_by
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.put("/{user_id}", response_model=dict)
async def update_user(
    user_id: str,
    user_data: dict,
    user_service: IUserBOService = Depends(get_user_service)
):
    """
    Update an existing user.
    
    Args:
        user_id: The User Id.
        user_data: User data to update.
        user_service: User service injection.
        
    Returns:
        Updated user data.
    """
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User ID is required"
            )
        
        user_uuid = UUID(user_id)
        
        # Get existing user
        existing_user = await user_service.get(user_uuid)
        if not existing_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Update fields
        if "identification" in user_data and user_data["identification"]:
            existing_user.identification = user_data["identification"]
        if "name" in user_data and user_data["name"]:
            existing_user.name = user_data["name"]
        if "last_name" in user_data and user_data["last_name"]:
            existing_user.last_name = user_data["last_name"]
        if "user_name" in user_data and user_data["user_name"]:
            existing_user.user_name = user_data["user_name"]
        if "email" in user_data and user_data["email"]:
            existing_user.email = user_data["email"]
        if "is_active" in user_data:
            existing_user.is_active = user_data["is_active"]
        if "updated_by" in user_data:
            existing_user.updated_by = user_data["updated_by"]
        
        updated_user = await user_service.update(existing_user)
        
        return {
            "id": str(updated_user.id),
            "identification": updated_user.identification,
            "name": updated_user.name,
            "last_name": updated_user.last_name,
            "birth_date": updated_user.birth_date.isoformat() if updated_user.birth_date else None,
            "user_name": updated_user.user_name,
            "email": updated_user.email,
            "is_active": updated_user.is_active,
            "avatar": updated_user.avatar,
            "role_id": str(updated_user.role_id) if updated_user.role_id else None,
            "created_at": updated_user.created_at.isoformat() if updated_user.created_at else None,
            "created_by": updated_user.created_by,
            "updated_at": updated_user.updated_at.isoformat() if updated_user.updated_at else None,
            "updated_by": updated_user.updated_by
        }
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid User ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.delete("/{user_id}", response_model=dict)
async def delete_user(
    user_id: str,
    user_service: IUserBOService = Depends(get_user_service)
):
    """
    Delete a user.
    
    Args:
        user_id: The User Id.
        user_service: User service injection.
        
    Returns:
        Deletion result.
    """
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User ID is required"
            )
        
        user_uuid = UUID(user_id)
        success = await user_service.delete(user_uuid)
        
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return {"message": "User deleted successfully"}
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid User ID format: {str(e)}"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
