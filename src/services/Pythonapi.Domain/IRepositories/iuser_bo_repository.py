"""
Repository interface to users.
"""
from typing import List, Optional
from uuid import UUID

from ....Core.Domain.irepository.irepository import IRepository
from ....Core.Domain.authentication_entities.user import User


class IUserBORepository(IRepository[User]):
    """
    Repository interface to users.
    """
    
    async def get_by_user_name(self, user_name: str) -> Optional[User]:
        """
        Gets a user by username.
        
        Args:
            user_name: User name to search.
            
        Returns:
            User entity if found, null otherwise.
        """
        pass
    
    async def get_by_email(self, user_email: str) -> Optional[User]:
        """
        Gets a user by email.
        
        Args:
            user_email: User email to search.
            
        Returns:
            User entity if found, null otherwise.
        """
        pass
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str, role: str, status: str) -> List[User]:
        """
        Gets users by page with optional filtering.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            filter: The filter to search.
            role: The user role.
            status: The user status.
            
        Returns:
            Users list according to the page.
        """
        pass
    
    async def get_all_filter(self, page_size: int, page_index: int, filter: str) -> List[User]:
        """
        Gets users by filter and page.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            filter: Filters to search (FirstName, LastName, and UserName).
            
        Returns:
            Users list according to the page and filter.
        """
        pass
