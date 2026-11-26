"""
User Controller - API endpoints for user operations using Services and DTOs.
"""
import os
from typing import List, Optional
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status, Query
from fastapi.responses import JSONResponse

from ...Pythonapi.Application.DTOs.user_dto import (
    UserCreateDTO,
    UserResponseDTO,
    UserUpdateDTO,
    UserLoginDTO,
    UserTokenDTO
)
from ...Pythonapi.Application.Validators.user_validator import UserValidator
from ...Pythonapi.Application.Services.user_service import UserService
from ...Pythonapi.Infrastructure.Repositories.user_repository import UserRepository


router = APIRouter(prefix="/api/users", tags=["users"])


def get_user_service() -> UserService:
    """Dependency injection for user service."""
    # In real implementation, get DIContainer from request context
    # For now, return a mock instance with mock repository
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    
    # Mock session - replace with real DI
    engine = create_engine(
        os.getenv("DATABASE_URL", "postgresql://postgres:CHANGE_ME@localhost:5432/pythonapi")
    )
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    session = SessionLocal()
    
    return UserService(UserRepository(session))


@router.post("/", response_model=UserResponseDTO, status_code=status.HTTP_201_CREATED)
async def create_user(
    user_dto: UserCreateDTO,
    user_service: UserService = Depends(get_user_service)
):
    """
    Create a new user using Services and DTOs.
    
    Args:
        user_dto: User creation data
        user_service: User service injection
        
    Returns:
        Created user information
        
    Raises:
        HTTPException: If validation fails (400) or server error (500).
    """
    try:
        # Validate input
        errors = UserValidator.validate_create_dto(user_dto)
        if errors:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        # Create user using service
        result = user_service.create_user(user_dto, created_by="api")
        return result
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/{user_id}", response_model=UserResponseDTO)
async def get_user(
    user_id: str,
    user_service: UserService = Depends(get_user_service)
):
    """
    Get user by ID using Services and DTOs.
    
    Args:
        user_id: User ID
        user_service: User service injection
        
    Returns:
        User information
        
    Raises:
        HTTPException: If user not found (404) or server error (500).
    """
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User ID is required"
            )
        
        result = user_service.get_user_by_id(user_id)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.get("/", response_model=List[UserResponseDTO])
async def get_all_users(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    user_service: UserService = Depends(get_user_service)
):
    """
    Get all users with pagination using Services and DTOs.
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        user_service: User service injection
        
    Returns:
        List of users
        
    Raises:
        HTTPException: If server error (500).
    """
    try:
        users = user_service.get_all_users()
        # Apply pagination
        return users[skip:skip + limit]
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.put("/{user_id}", response_model=UserResponseDTO)
async def update_user(
    user_id: str,
    user_dto: UserUpdateDTO,
    user_service: UserService = Depends(get_user_service)
):
    """
    Update existing user using Services and DTOs.
    
    Args:
        user_id: User ID
        user_dto: User update data
        user_service: User service injection
        
    Returns:
        Updated user information
        
    Raises:
        HTTPException: If user not found (404), validation fails (400) or server error (500).
    """
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User ID is required"
            )
        
        # Validate input
        errors = UserValidator.validate_update_dto(user_dto)
        if errors:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"errors": errors}
            )
        
        result = user_service.update_user(user_id, user_dto, updated_by="api")
        if not result:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: str,
    user_service: UserService = Depends(get_user_service)
):
    """
    Delete user by ID using Services and DTOs.
    
    Args:
        user_id: User ID
        user_service: User service injection
        
    Returns:
        No content if successful
        
    Raises:
        HTTPException: If user not found (404) or server error (500).
    """
    try:
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User ID is required"
            )
        
        success = user_service.delete_user(user_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        return None
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )


@router.post("/login", response_model=UserTokenDTO)
async def login_user(
    login_dto: UserLoginDTO,
    user_service: UserService = Depends(get_user_service)
):
    """
    Authenticate user and return token using Services and DTOs.
    
    Args:
        login_dto: Login credentials
        user_service: User service injection
        
    Returns:
        Authentication token
        
    Raises:
        HTTPException: If authentication fails (401) or server error (500).
    """
    try:
        result = user_service.authenticate_user(login_dto)
        if not result:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid credentials"
            )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal server error: {str(e)}"
        )
