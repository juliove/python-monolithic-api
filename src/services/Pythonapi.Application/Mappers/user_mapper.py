"""
User Mapper - Converts between Domain, DTOs and Database Models.
"""
from typing import List
from uuid import UUID

from src.Core.Domain.authentication_entities.user import User
from src.services.Pythonapi.Application.DTOs.user_dto import (
    UserCreateDTO,
    UserResponseDTO,
    UserUpdateDTO
)
from src.services.Pythonapi.Infrastructure.Database.Models.user_model import UserModel


class UserMapper:
    """Mapper for User entity conversions."""
    
    @staticmethod
    def dto_to_domain(create_dto: UserCreateDTO) -> User:
        """Convert UserCreateDTO to User domain entity."""
        user = User()
        user.identification = create_dto.identification
        user.name = create_dto.name
        user.last_name = create_dto.last_name
        user.email = create_dto.email
        user.set_password(create_dto.password)
        user.role_id = UUID(create_dto.role_id)
        return user
    
    @staticmethod
    def domain_to_dto(user: User) -> UserResponseDTO:
        """Convert User domain entity to UserResponseDTO."""
        return UserResponseDTO(
            id=str(user.id),
            identification=user.identification,
            name=user.name,
            last_name=user.last_name,
            email=user.email,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
            role_id=str(user.role_id)
        )
    
    @staticmethod
    def domain_to_model(user: User) -> UserModel:
        """Convert User domain entity to UserModel."""
        return UserModel.from_domain(user)
    
    @staticmethod
    def model_to_domain(model: UserModel) -> User:
        """Convert UserModel to User domain entity."""
        return model.to_domain()
    
    @staticmethod
    def update_dto_to_domain(user: User, update_dto: UserUpdateDTO) -> User:
        """Apply UserUpdateDTO to existing User domain entity."""
        if update_dto.name is not None:
            user.name = update_dto.name
        if update_dto.last_name is not None:
            user.last_name = update_dto.last_name
        if update_dto.email is not None:
            user.email = update_dto.email
        if update_dto.is_active is not None:
            if update_dto.is_active:
                user.activate()
            else:
                user.deactivate()
        return user
    
    @staticmethod
    def domains_to_dtos(users: List[User]) -> List[UserResponseDTO]:
        """Convert list of User domain entities to DTOs."""
        return [UserMapper.domain_to_dto(user) for user in users]
