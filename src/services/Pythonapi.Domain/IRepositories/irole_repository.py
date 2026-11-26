"""
Repository interface to manage role entities.
"""
from typing import List, Optional
from uuid import UUID

from ....Core.Domain.irepository.irepository import IRepository
from ....Core.Domain.authentication_entities.role import Role


class IRoleRepository(IRepository[Role]):
    """
    Repository interface to manage role entities.
    """
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str, is_active: Optional[bool] = None) -> List[Role]:
        """
        Gets roles by page.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            filter: The filter to search.
            is_active: Indicates if role is active (optional).
            
        Returns:
            Roles list according to the page.
        """
        pass
    
    async def get_by_role_name(self, role_name: str) -> Optional[Role]:
        """
        Gets a role by name.
        
        Args:
            role_name: Role name to search.
            
        Returns:
            Role entity if found, null otherwise.
        """
        pass
    
    async def get_by_role_code(self, role_code: str) -> Optional[Role]:
        """
        Gets a role by code.
        
        Args:
            role_code: Role code.
            
        Returns:
            Role entity if found, null otherwise.
        """
        pass
