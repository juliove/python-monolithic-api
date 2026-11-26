"""
Repository interface to manage rule action entities.
"""
from typing import List
from uuid import UUID

from ....Core.Domain.irepository.irepository import IRepository
from ....Core.Domain.authentication_entities.rule_action import RuleAction


class IRuleActionRepository(IRepository[RuleAction]):
    """
    Repository interface to manage rule action entities.
    """
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str) -> List[RuleAction]:
        """
        Gets rule actions by page and filter.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            filter: The filter to search.
            
        Returns:
            Rule actions list according to the page and filter.
        """
        pass
