"""
Repository interface to customers.
"""
from typing import List, Optional
from uuid import UUID

from ....Core.Domain.irepository.irepository import IRepository
from ....Core.Domain.authentication_entities.customer import Customer


class ICustomerRepository(IRepository[Customer]):
    """
    Repository interface to customers.
    """
    
    async def get_by_identification(self, identification: str, is_create_or_edit: bool = False) -> Optional[Customer]:
        """
        Gets a customer by identification.
        
        Args:
            identification: Customer identification to search.
            is_create_or_edit: Indicates if this is for create or edit operation.
            
        Returns:
            Customer entity if found, null otherwise.
        """
        pass
    
    async def get_by_email(self, user_email: str, is_create_or_edit: bool = False) -> Optional[Customer]:
        """
        Gets a customer by email.
        
        Args:
            user_email: Customer email to search.
            is_create_or_edit: Indicates if this is for create or edit operation.
            
        Returns:
            Customer entity if found, null otherwise.
        """
        pass
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str) -> List[Customer]:
        """
        Gets customers by filter and page.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            filter: Filters to search (FirstName, LastName, and Email).
            
        Returns:
            Customers list according to the page and filter.
        """
        pass
