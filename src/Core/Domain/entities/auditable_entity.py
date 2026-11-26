"""
Base entity class that provides audit trail properties for tracking entity changes.
"""
from datetime import datetime
from typing import Optional


class AuditableEntity:
    """
    Base entity class that provides audit trail properties for tracking entity changes.
    """
    
    def __init__(self) -> None:
        """Initialize a new instance of the AuditableEntity class."""
        self._created_at: datetime = datetime.utcnow()
        self._created_by: str = ""
        self._updated_at: Optional[datetime] = None
        self._updated_by: Optional[str] = None
    
    @property
    def created_at(self) -> datetime:
        """Date and time when the entity was created."""
        return self._created_at
    
    @created_at.setter
    def created_at(self, value: datetime) -> None:
        self._created_at = value
    
    @property
    def created_by(self) -> str:
        """User identifier or name who created the entity."""
        return self._created_by
    
    @created_by.setter
    def created_by(self, value: str) -> None:
        if len(value) > 100:
            raise ValueError("Created by cannot exceed 100 characters")
        self._created_by = value
    
    @property
    def updated_at(self) -> Optional[datetime]:
        """Date and time when the entity was last updated."""
        return self._updated_at
    
    @updated_at.setter
    def updated_at(self, value: Optional[datetime]) -> None:
        self._updated_at = value
    
    @property
    def updated_by(self) -> Optional[str]:
        """User identifier or name who last updated the entity."""
        return self._updated_by
    
    @updated_by.setter
    def updated_by(self, value: Optional[str]) -> None:
        if value is not None and len(value) > 100:
            raise ValueError("Updated by cannot exceed 100 characters")
        self._updated_by = value
