"""
Repository interface to manage rule entities.
"""
from typing import List
from uuid import UUID

from ....Core.Domain.irepository.irepository import IRepository
from ....Core.Domain.authentication_entities.rule import Rule


class IRuleRepository(IRepository[Rule]):
    """
    Repository interface to manage rule entities.
    """
    
    async def get_paginated(self, page_size: int, page_index: int) -> List[Rule]:
        """
        Gets rules by page.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            
        Returns:
            Rules list according to the page.
        """
        pass
