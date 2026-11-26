"""
Enumeration for user or entity status.
"""
from enum import Enum


class StatusEnum(Enum):
    """
    Enumeration for user or entity status.
    """
    
    INACTIVE = 0
    """Inactive status."""
    
    ACTIVE = 1
    """Active status."""
    
    PENDING = 2
    """Pending status."""
    
    @classmethod
    def from_value(cls, value: int) -> 'StatusEnum':
        """
        Create StatusEnum from integer value.
        
        Args:
            value: Integer value
            
        Returns:
            StatusEnum instance
            
        Raises:
            ValueError: If value is not a valid status
        """
        for status in cls:
            if status.value == value:
                return status
        raise ValueError(f"Invalid status value: {value}")
    
    @property
    def is_active(self) -> bool:
        """Check if status is active."""
        return self == StatusEnum.ACTIVE
    
    @property
    def is_inactive(self) -> bool:
        """Check if status is inactive."""
        return self == StatusEnum.INACTIVE
    
    @property
    def is_pending(self) -> bool:
        """Check if status is pending."""
        return self == StatusEnum.PENDING
    
    def __str__(self) -> str:
        """Return string representation of the status."""
        return self.name.lower()
    
    def __repr__(self) -> str:
        """Return detailed string representation."""
        return f"StatusEnum.{self.name}={self.value}"
