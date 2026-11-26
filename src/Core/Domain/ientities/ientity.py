"""
Generic interface representing an entity with a primary key.
"""
from abc import ABC, abstractmethod
from typing import TypeVar, Protocol
from uuid import UUID


TKey = TypeVar('TKey', bound=object)


class IEntity(Protocol[TKey]):
    """
    Generic interface representing an entity with a primary key.
    """
    
    @property
    @abstractmethod
    def id(self) -> TKey:
        """
        Gets the primary key identifier for the entity.
        Id may be of type string, int, UUID, custom type, etc.
        """
        pass


class IConcurrencyAware(ABC):
    """
    Interface for entities that support optimistic concurrency control.
    """
    
    @property
    @abstractmethod
    def version(self) -> bytes:
        """
        Gets the version number used for concurrency control.
        """
        pass
