"""
Repository abstract class with base functions.
"""
from abc import ABC
from typing import Generic, TypeVar, List, Optional, Type
from uuid import UUID
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError

from ....Core.Domain.irepository.irepository import IRepository
from ....context.DataContext.context_db import ContextDB

TEntity = TypeVar('TEntity')


class Repository(IRepository[TEntity], Generic[TEntity], ABC):
    """
    Repository abstract class with base functions.
    """
    
    def __init__(self, context: ContextDB, entity_class: Type[TEntity]):
        """
        Initialize repository with database context and entity class.
        
        Args:
            context: The database context.
            entity_class: The entity class type.
        """
        self._context = context
        self._entity_class = entity_class
    
    async def get(self, id: UUID) -> TEntity:
        """
        Gets a record by identifier.
        
        Args:
            id: Record identifier.
            
        Returns:
            The record if found.
            
        Raises:
            KeyError: If the record is not found.
        """
        try:
            entity = self._context.query(self._entity_class).filter(
                getattr(self._entity_class, 'id') == id
            ).first()
            
            if entity is None:
                raise KeyError(f"{self._entity_class.__name__} with id '{id}' was not found.")
            
            return entity
        except SQLAlchemyError as ex:
            self._context.rollback()
            raise
    
    async def get_total_count(self) -> int:
        """
        Gets the total count of records.
        
        Returns:
            The total number of records.
        """
        try:
            return self._context.query(self._entity_class).count()
        except SQLAlchemyError as ex:
            self._context.rollback()
            raise
    
    async def get_all(self) -> List[TEntity]:
        """
        Gets all records.
        
        Returns:
            List of all records.
        """
        try:
            return self._context.query(self._entity_class).all()
        except SQLAlchemyError as ex:
            self._context.rollback()
            raise
    
    async def insert(self, entity: TEntity) -> TEntity:
        """
        Adds a new record.
        
        Args:
            entity: Record to add.
            
        Returns:
            The record added.
            
        Raises:
            ValueError: If the record is null or could not be saved.
        """
        if entity is None:
            raise ValueError("Entity cannot be null")
        
        try:
            self._context.add(entity)
            await self._context.save_changes()
            return entity
        except (SQLAlchemyError, IntegrityError) as ex:
            self._context.rollback()
            raise ValueError(f"Failed to insert {self._entity_class.__name__}: {str(ex)}")
    
    async def update(self, entity: TEntity) -> TEntity:
        """
        Updates a record.
        
        Args:
            entity: Record to update.
            
        Returns:
            The record updated.
            
        Raises:
            ValueError: If the record is null or could not be saved.
        """
        if entity is None:
            raise ValueError("Entity cannot be null")
        
        try:
            self._context.query(self._entity_class).filter(
                getattr(self._entity_class, 'id') == getattr(entity, 'id')
            ).update(entity.__dict__)
            await self._context.save_changes()
            return entity
        except (SQLAlchemyError, IntegrityError) as ex:
            self._context.rollback()
            raise ValueError(f"Failed to update {self._entity_class.__name__}: {str(ex)}")
    
    async def delete(self, entity: TEntity) -> bool:
        """
        Deletes a record.
        
        Args:
            entity: Record to delete.
            
        Returns:
            True if the record was deleted.
            
        Raises:
            ValueError: If the record is null or could not be deleted.
        """
        if entity is None:
            raise ValueError("Entity cannot be null")
        
        try:
            self._context.delete(entity)
            await self._context.save_changes()
            return True
        except (SQLAlchemyError, IntegrityError) as ex:
            self._context.rollback()
            raise ValueError(f"Failed to delete {self._entity_class.__name__}: {str(ex)}")
