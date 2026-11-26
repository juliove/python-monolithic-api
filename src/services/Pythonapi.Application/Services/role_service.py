"""
Role Service implementation for managing role operations.
"""
from typing import List, Optional
from uuid import UUID
from datetime import datetime

from ..IServices.irole_service import IRoleService
from ...Core.Application.DTOs.role_model import RoleModel


class RoleService(IRoleService):
    """
    Role Service implementation for managing role operations.
    """
    
    def __init__(self, role_repository=None, mapper=None):
        """
        Initialize Role Service.
        
        Args:
            role_repository: Role repository instance
            mapper: Mapper instance for DTO conversions
        """
        self._repository = role_repository
        self._mapper = mapper
        # Mock storage for demonstration
        self._roles_db: List[RoleModel] = []
    
    async def get_by_id(self, role_id: str) -> Optional[RoleModel]:
        """
        Gets a role by ID.
        
        Args:
            role_id: Role ID to search.
            
        Returns:
            Role model if found, null otherwise.
        """
        try:
            role = next((r for r in self._roles_db if r.id == role_id), None)
            return role
        except Exception:
            return None
    
    async def get_by_code(self, code: str, is_create_or_edit: bool = False) -> Optional[RoleModel]:
        """
        Gets a role by code.
        
        Args:
            code: Role code to search.
            is_create_or_edit: Indicates if this is for create or edit operation.
            
        Returns:
            Role model if found, null otherwise.
        """
        try:
            role = next((r for r in self._roles_db if r.code == code), None)
            return role
        except Exception:
            return None
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str) -> List[RoleModel]:
        """
        Gets roles by filter and page.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            filter: Filters to search (Name and Code).
            
        Returns:
            Roles list according to page and filter.
        """
        try:
            # Simple mock implementation
            start_index = page_index * page_size
            end_index = start_index + page_size
            return self._roles_db[start_index:end_index]
        except Exception:
            return []
    
    async def create(self, role: RoleModel, created_by: str) -> RoleModel:
        """
        Creates a new role.
        
        Args:
            role: Role model to create.
            created_by: User who created the role.
            
        Returns:
            Created role model.
        """
        try:
            # Generate new ID if not present
            if not role.id:
                role.id = str(UUID())
            
            # Set audit fields
            role.created_at = datetime.utcnow()
            role.created_by = created_by
            role.updated_at = None
            role.updated_by = None
            
            # Add to mock database
            self._roles_db.append(role)
            return role
        except Exception as e:
            raise Exception(f"Error creating role: {str(e)}")
    
    async def update(self, role: RoleModel, updated_by: str) -> RoleModel:
        """
        Updates an existing role.
        
        Args:
            role: Role model with updated data.
            updated_by: User who updated the role.
            
        Returns:
            Updated role model.
        """
        try:
            # Find existing role
            index = next((i for i, r in enumerate(self._roles_db) if r.id == role.id), None)
            if index is None:
                raise Exception("Role not found")
            
            # Update audit fields
            role.updated_at = datetime.utcnow()
            role.updated_by = updated_by
            
            # Update in mock database
            self._roles_db[index] = role
            return role
        except Exception as e:
            raise Exception(f"Error updating role: {str(e)}")
    
    async def delete(self, role_id: str) -> bool:
        """
        Deletes a role by ID.
        
        Args:
            role_id: Role ID to delete.
            
        Returns:
            True if deleted successfully, false otherwise.
        """
        try:
            index = next((i for i, r in enumerate(self._roles_db) if r.id == role_id), None)
            if index is None:
                return False
            
            del self._roles_db[index]
            return True
        except Exception:
            return False
    
    async def assign_to_user(self, user_id: str, role_ids: List[str], assigned_by: str) -> bool:
        """
        Assigns multiple roles to a user.
        
        Args:
            user_id: User ID to assign roles to.
            role_ids: List of role IDs to assign.
            assigned_by: User who performed the assignment.
            
        Returns:
            True if assigned successfully, false otherwise.
        """
        try:
            # Mock implementation - in real app, would update user_roles table
            return True
        except Exception:
            return False
    
    async def remove_from_user(self, user_id: str, role_id: str, removed_by: str) -> bool:
        """
        Removes a role from a user.
        
        Args:
            user_id: User ID to remove role from.
            role_id: Role ID to remove.
            removed_by: User who performed the removal.
            
        Returns:
            True if removed successfully, false otherwise.
        """
        try:
            # Mock implementation - in real app, would update user_roles table
            return True
        except Exception:
            return False
