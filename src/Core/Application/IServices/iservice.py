"""
Generic service interface for managing domain models with CRUD operations.
"""
from abc import ABC, abstractmethod
from typing import Generic, TypeVar, List, Optional
from uuid import UUID

TModel = TypeVar('TModel')


class IService(ABC, Generic[TModel]):
    """
    Generic service interface for managing domain models with CRUD operations.
    """
    
    @abstractmethod
    async def get(self, id: UUID) -> Optional[TModel]:
        """
        Gets a record by identifier.
        
        Args:
            id: Record identifier.
            
        Returns:
            The record if found; otherwise, None.
        """
        pass
    
    @abstractmethod
    async def get_total_count(self) -> int:
        """
        Gets the total count of records.
        
        Returns:
            The total number of records.
        """
        pass
    
    @abstractmethod
    async def get_all(self) -> List[TModel]:
        """
        Gets all records.
        
        Returns:
            List of all records.
        """
        pass
    
    @abstractmethod
    async def insert(self, model: TModel) -> TModel:
        """
        Adds a new record.
        
        Args:
            model: Record to add.
            
        Returns:
            The record added.
        """
        pass
    
    @abstractmethod
    async def update(self, model: TModel) -> TModel:
        """
        Updates a record.
        
        Args:
            model: Record to update.
            
        Returns:
            The record updated.
        """
        pass
    
    @abstractmethod
    async def delete(self, id: UUID) -> bool:
        """
        Deletes a record by identifier.
        
        Args:
            id: Record identifier.
            
        Returns:
            True if the record was deleted; otherwise, False.
        """
        pass
