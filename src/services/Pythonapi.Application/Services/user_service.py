"""
User Application Service.
"""
from typing import Optional, List
from uuid import UUID

from src.Core.Domain.authentication_entities.user import User
from src.services.Pythonapi.Application.DTOs.user_dto import (
    UserCreateDTO,
    UserResponseDTO,
    UserUpdateDTO,
    UserLoginDTO,
    UserTokenDTO
)
from src.services.Pythonapi.Application.Mappers.user_mapper import UserMapper
from src.services.Pythonapi.Infrastructure.Repositories.user_repository import UserRepository


class UserService:
    """Service for user business operations."""
    
    def __init__(self, user_repository: UserRepository):
        self._user_repository = user_repository
    
    def create_user(self, user_dto: UserCreateDTO, created_by: str = "system") -> UserResponseDTO:
        """Create a new user."""
        # Convert DTO to domain entity using mapper
        user = UserMapper.dto_to_domain(user_dto)
        user.created_by = created_by
        
        # Validate business rules
        if not user.validate_email():
            raise ValueError("Invalid email format")
        
        # Save to database
        saved_user = self._user_repository.save(user)
        
        # Convert to response DTO using mapper
        return UserMapper.domain_to_dto(saved_user)
    
    def get_user_by_id(self, user_id: str) -> Optional[UserResponseDTO]:
        """Get user by ID."""
        user = self._user_repository.find_by_id(UUID(user_id))
        if not user:
            return None
        
        return UserMapper.domain_to_dto(user)
    
    def get_user_by_email(self, email: str) -> Optional[UserResponseDTO]:
        """Get user by email."""
        user = self._user_repository.find_by_email(email)
        if not user:
            return None
        
        return UserMapper.domain_to_dto(user)
    
    def update_user(self, user_id: str, user_dto: UserUpdateDTO, updated_by: str = "system") -> Optional[UserResponseDTO]:
        """Update existing user."""
        user = self._user_repository.find_by_id(UUID(user_id))
        if not user:
            return None
        
        # Apply updates using mapper
        updated_user = UserMapper.update_dto_to_domain(user, user_dto)
        updated_user.updated_by = updated_by
        
        # Save changes
        saved_user = self._user_repository.update(updated_user)
        if not saved_user:
            return None
        
        return UserMapper.domain_to_dto(saved_user)
    
    def delete_user(self, user_id: str) -> bool:
        """Delete user by ID."""
        return self._user_repository.delete(UUID(user_id))
    
    def get_all_users(self) -> List[UserResponseDTO]:
        """Get all users."""
        users = self._user_repository.find_all()
        return UserMapper.domains_to_dtos(users)
    
    def authenticate_user(self, login_dto: UserLoginDTO) -> Optional[UserTokenDTO]:
        """Authenticate user and return token."""
        user = self._user_repository.find_by_email(login_dto.email)
        if not user or not user.is_active:
            return None
        
        if not user.is_valid_password(login_dto.password):
            return None
        
        # In real implementation, generate JWT token
        return UserTokenDTO(
            access_token="mock_access_token",
            refresh_token="mock_refresh_token",
            token_type="bearer",
            expires_in=3600
        )
