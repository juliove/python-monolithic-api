"""
Base DTO class that provides common properties for all DTOs.
"""
from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class BaseDTO(BaseModel):
    """
    Base DTO class that provides common properties for all DTOs.
    """
    
    id: Optional[str] = Field(None, description="Unique identifier")
    created_at: Optional[datetime] = Field(None, description="Creation timestamp")
    updated_at: Optional[datetime] = Field(None, description="Last update timestamp")
    created_by: Optional[str] = Field(None, description="Created by user")
    updated_by: Optional[str] = Field(None, description="Updated by user")
    
    class Config:
        """Pydantic configuration."""
        from_attributes = True  # Allow ORM models to be converted to DTOs
        
    def __init__(self, **data):
        """Initialize DTO with optional ID generation."""
        if 'id' not in data or data['id'] is None:
            data['id'] = str(uuid4())
        super().__init__(**data)
    
    @property
    def uuid(self) -> UUID:
        """Get ID as UUID object."""
        return UUID(self.id) if self.id else None
    
    def __eq__(self, other) -> bool:
        """Check equality based on ID."""
        if not isinstance(other, BaseDTO):
            return False
        return self.id == other.id
    
    def __hash__(self) -> int:
        """Generate hash based on ID."""
        return hash(self.id) if self.id else hash(super())
    
    def __str__(self) -> str:
        """Return string representation of the DTO."""
        return f"{self.__class__.__name__}(id={self.id})"
