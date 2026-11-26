"""
Customer Service implementation for managing customer operations.
"""
from typing import List, Optional
from uuid import UUID
from datetime import datetime

from ..IServices.icustomer_service import ICustomerService
from src.Core.Domain.authentication_entities.customer import Customer


class CustomerService(ICustomerService):
    """
    Customer Service implementation for managing customer operations.
    """
    
    def __init__(self, customer_repository=None, mapper=None):
        """
        Initialize Customer Service.
        
        Args:
            customer_repository: Customer repository instance
            mapper: Mapper instance for DTO conversions
        """
        self._repository = customer_repository
        self._mapper = mapper
        # Mock storage for demonstration
        self._customers_db: List[Customer] = []
    
    async def get_by_id(self, customer_id: str) -> Optional[Customer]:
        """
        Gets a customer by ID.
        
        Args:
            customer_id: Customer ID to search.
            
        Returns:
            Customer entity if found, null otherwise.
        """
        try:
            customer = next((c for c in self._customers_db if str(c.id) == customer_id), None)
            return customer
        except Exception:
            return None
    
    async def get_by_identification(self, identification: str, is_create_or_edit: bool = False) -> Optional[Customer]:
        """
        Gets a customer by identification.
        
        Args:
            identification: Customer identification to search.
            is_create_or_edit: Indicates if this is for create or edit operation.
            
        Returns:
            Customer entity if found, null otherwise.
        """
        try:
            customer = next((c for c in self._customers_db if c.identification == identification), None)
            return customer
        except Exception:
            return None
    
    async def get_by_email(self, email: str, is_create_or_edit: bool = False) -> Optional[Customer]:
        """
        Gets a customer by email.
        
        Args:
            email: Customer email to search.
            is_create_or_edit: Indicates if this is for create or edit operation.
            
        Returns:
            Customer entity if found, null otherwise.
        """
        try:
            customer = next((c for c in self._customers_db if c.email == email), None)
            return customer
        except Exception:
            return None
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str) -> List[Customer]:
        """
        Gets customers by filter and page.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            filter: Filters to search (FirstName, LastName, and Email).
            
        Returns:
            Customers list according to page and filter.
        """
        try:
            # Simple mock implementation
            start_index = page_index * page_size
            end_index = start_index + page_size
            return self._customers_db[start_index:end_index]
        except Exception:
            return []
    
    async def create(self, customer: Customer, created_by: str) -> Customer:
        """
        Creates a new customer.
        
        Args:
            customer: Customer entity to create.
            created_by: User who created the customer.
            
        Returns:
            Created customer entity.
        """
        try:
            # Set audit fields
            customer.created_by = created_by
            customer.created_at = datetime.utcnow()
            
            # Add to mock database
            self._customers_db.append(customer)
            return customer
        except Exception as e:
            raise Exception(f"Error creating customer: {str(e)}")
    
    async def update(self, customer: Customer, updated_by: str) -> Customer:
        """
        Updates an existing customer.
        
        Args:
            customer: Customer entity with updated data.
            updated_by: User who updated the customer.
            
        Returns:
            Updated customer entity.
        """
        try:
            # Find existing customer
            index = next((i for i, c in enumerate(self._customers_db) if str(c.id) == str(customer.id)), None)
            if index is None:
                raise Exception("Customer not found")
            
            # Update audit fields
            customer.updated_at = datetime.utcnow()
            customer.updated_by = updated_by
            
            # Update in mock database
            self._customers_db[index] = customer
            return customer
        except Exception as e:
            raise Exception(f"Error updating customer: {str(e)}")
    
    async def delete(self, customer_id: str) -> bool:
        """
        Deletes a customer by ID.
        
        Args:
            customer_id: Customer ID to delete.
            
        Returns:
            True if deleted successfully, false otherwise.
        """
        try:
            index = next((i for i, c in enumerate(self._customers_db) if str(c.id) == customer_id), None)
            if index is None:
                return False
            
            del self._customers_db[index]
            return True
        except Exception:
            return False
