"""
Service interface to manage customer information.
"""
from typing import List, Optional
from uuid import UUID

from ....Core.Application.IServices.iservice import IService
from ....Core.Application.Models.customer_model import CustomerModel


class ICustomerService(IService[CustomerModel]):
    """
    Service interface to manage customer information.
    """
    
    async def get_by_identification(self, identification: str, is_create_or_edit: bool = False) -> Optional[CustomerModel]:
        """
        Gets a customer by identification.
        
        Args:
            identification: Customer identification to search.
            is_create_or_edit: Indicates if this is for create or edit operation.
            
        Returns:
            Customer model if found, null otherwise.
        """
        pass
    
    async def get_by_email(self, email: str, is_create_or_edit: bool = False) -> Optional[CustomerModel]:
        """
        Gets a customer by email.
        
        Args:
            email: Customer email to search.
            is_create_or_edit: Indicates if this is for create or edit operation.
            
        Returns:
            Customer model if found, null otherwise.
        """
        pass
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str) -> List[CustomerModel]:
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
