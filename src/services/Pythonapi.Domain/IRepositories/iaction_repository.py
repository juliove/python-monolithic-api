"""
Repository interface to manage action entities.
"""
from typing import List
from uuid import UUID

from ....Core.Domain.irepository.irepository import IRepository
from ....Core.Domain.authentication_entities.action import Action


class IActionRepository(IRepository[Action]):
    """
    Repository interface to manage action entities.
    """
    
    async def get_paginated(self, page_size: int, page_index: int) -> List[Action]:
        """
        Gets actions by page.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            
        Returns:
            Actions list according to the page.
        """
        pass
