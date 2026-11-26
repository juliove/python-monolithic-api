"""
Service interface to manage the user information.
"""
from typing import List, Optional
from uuid import UUID

from ....Core.Application.IServices.iservice import IService
from ....Core.Application.Models.user_bo_model import UserBOModel


class IUserBOService(IService[UserBOModel]):
    """
    Service interface to manage the user information.
    """
    
    async def get_by_user_name(self, user_name: str) -> Optional[UserBOModel]:
        """
        Gets a user by username.
        
        Args:
            user_name: User name to search.
            
        Returns:
            User model if found, null otherwise.
        """
        pass
    
    async def get_by_email(self, email: str) -> Optional[UserBOModel]:
        """
        Gets a user by email.
        
        Args:
            email: User email to search.
            
        Returns:
            User model if found, null otherwise.
        """
        pass
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str, role: str, status: str) -> List[UserBOModel]:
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
