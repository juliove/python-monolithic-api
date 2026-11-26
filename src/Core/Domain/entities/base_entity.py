"""
Base entity class that provides common properties for all domain entities.
"""
from uuid import UUID, uuid4
from .auditable_entity import AuditableEntity


class BaseEntity(AuditableEntity):
    """
    Base entity class that provides common properties for all domain entities.
    """
    
    def __init__(self, id: UUID = None) -> None:
        """
        Initialize a new instance of the BaseEntity class.
        
        Args:
            id: Optional UUID for the entity. If not provided, a new UUID will be generated.
        """
        super().__init__()
        self._id: UUID = id or uuid4()
    
    @property
    def id(self) -> UUID:
        """Primary key identifier for the entity."""
        return self._id
    
    @id.setter
    def id(self, value: UUID) -> None:
        self._id = value
    
    def __eq__(self, other) -> bool:
        """Check equality based on ID."""
        if not isinstance(other, BaseEntity):
            return False
        return self.id == other.id
    
    def __hash__(self) -> int:
        """Return hash based on ID."""
        return hash(self.id)
    
    def __str__(self) -> str:
        """Return string representation of the entity."""
        return f"{self.__class__.__name__}(id={self.id})"
