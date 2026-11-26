"""
Base Repository Implementation.
"""
from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Optional, List
from sqlalchemy.orm import Session

T = TypeVar('T')


class BaseRepository(Generic[T], ABC):
    """Base repository with common operations."""
    
    def __init__(self, session: Session, model_class):
        self._session = session
        self._model_class = model_class
    
    @abstractmethod
    def save(self, entity: T) -> T:
        """Save entity to database."""
        pass
    
    @abstractmethod
    def find_by_id(self, entity_id) -> Optional[T]:
        """Find entity by ID."""
        pass
    
    @abstractmethod
    def find_all(self) -> List[T]:
        """Find all entities."""
        pass
    
    @abstractmethod
    def update(self, entity: T) -> Optional[T]:
        """Update existing entity."""
        pass
    
    @abstractmethod
    def delete(self, entity_id) -> bool:
        """Delete entity by ID."""
        pass
