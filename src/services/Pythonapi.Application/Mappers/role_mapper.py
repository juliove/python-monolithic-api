"""
Role Mapper - Converts between Domain, DTOs and Database Models.
"""
from typing import List
from uuid import UUID

from src.Core.Domain.authentication_entities.role import Role
from src.services.Pythonapi.Application.DTOs.role_dto import (
    RoleCreateDTO,
    RoleResponseDTO,
    RoleUpdateDTO
)
from src.services.Pythonapi.Infrastructure.Database.Models.role_model import RoleModel


class RoleMapper:
    """Mapper for Role entity conversions."""
    
    @staticmethod
    def dto_to_domain(create_dto: RoleCreateDTO) -> Role:
        """Convert RoleCreateDTO to Role domain entity."""
        role = Role()
        role.name = create_dto.name
        role.code = create_dto.code
        role.description = create_dto.description
        return role
    
    @staticmethod
    def domain_to_dto(role: Role) -> RoleResponseDTO:
        """Convert Role domain entity to RoleResponseDTO."""
        return RoleResponseDTO(
            id=str(role.id),
            name=role.name,
            code=role.code,
            description=role.description,
            is_active=role.is_active,
            created_at=str(role.created_at),
            updated_at=str(role.updated_at) if role.updated_at else None
        )
    
    @staticmethod
    def domain_to_model(role: Role) -> RoleModel:
        """Convert Role domain entity to RoleModel."""
        return RoleModel.from_domain(role)
    
    @staticmethod
    def model_to_domain(model: RoleModel) -> Role:
        """Convert RoleModel to Role domain entity."""
        return model.to_domain()
    
    @staticmethod
    def update_dto_to_domain(role: Role, update_dto: RoleUpdateDTO) -> Role:
        """Apply RoleUpdateDTO to existing Role domain entity."""
        if update_dto.name is not None:
            role.name = update_dto.name
        if update_dto.description is not None:
            role.description = update_dto.description
        if update_dto.is_active is not None:
            if update_dto.is_active:
                role.activate()
            else:
                role.deactivate()
        return role
    
    @staticmethod
    def domains_to_dtos(roles: List[Role]) -> List[RoleResponseDTO]:
        """Convert list of Role domain entities to DTOs."""
        return [RoleMapper.domain_to_dto(role) for role in roles]
