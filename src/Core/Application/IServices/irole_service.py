"""
Service interface to manage the role information.
"""
from typing import List, Optional
from uuid import UUID

from .iservice import IService
from ..Models.role_model import RoleModel


class IRoleService(IService[RoleModel]):
    """
    Service interface to manage the role information.
    """
    
    @abstractmethod
    async def get_paginated(self, page_size: int, page_index: int, filter: str, is_active: Optional[bool] = None) -> List[RoleModel]:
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
