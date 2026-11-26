"""
Generic repository interface providing CRUD operations for domain entities.
"""
from abc import ABC, abstractmethod
from typing import Generic, TypeVar, List, Optional
from uuid import UUID

TEntity = TypeVar('TEntity')


class IRepository(ABC, Generic[TEntity]):
    """
    Generic repository interface providing CRUD operations for domain entities.
    """
    
    @abstractmethod
    async def get(self, id: UUID) -> Optional[TEntity]:
        """
        Gets an entity by identifier.
        
        Args:
            id: Record identifier.
            
        Returns:
            The entity if found; otherwise, None.
        """
        pass
    
    @abstractmethod
    async def get_total_count(self) -> int:
        """
        Gets the total count of entities.
        
        Returns:
            The total number of entities.
        """
        pass
    
    @abstractmethod
    async def get_all(self) -> List[TEntity]:
        """
        Gets all entities.
        
        Returns:
            List of all entities.
        """
        pass
    
    @abstractmethod
    async def insert(self, entity: TEntity) -> TEntity:
        """
        Adds a new entity.
        
        Args:
            entity: Entity to add.
            
        Returns:
            The entity added.
        """
        pass
    
    @abstractmethod
    async def update(self, entity: TEntity) -> TEntity:
        """
        Updates an entity.
        
        Args:
            entity: Entity to update.
            
        Returns:
            The entity updated.
        """
        pass
    
    @abstractmethod
    async def delete(self, entity: TEntity) -> bool:
        """
        Deletes an entity.
        
        Args:
            entity: Entity to delete.
            
        Returns:
            True if the entity was deleted; otherwise, False.
        """
        pass
