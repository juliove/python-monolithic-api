"""
Customer entity representing a customer in the system.
"""
from datetime import datetime
from typing import Optional
from uuid import UUID

from ..entities.base_entity import BaseEntity


class Customer(BaseEntity):
    """
    Customer entity representing a customer in the system.
    """
    
    def __init__(self, id: UUID = None) -> None:
        """Initialize a new instance of Customer class."""
        super().__init__(id)
        self._name: str = ""
        self._last_name: str = ""
        self._identification: str = ""
        self._email: str = ""
        self._phone: Optional[str] = None
        self._address: Optional[str] = None
        self._is_active: bool = True
    
    @property
    def name(self) -> str:
        """Customer first name."""
        return self._name
    
    @name.setter
    def name(self, value: str) -> None:
        if len(value) < 1 or len(value) > 25:
            raise ValueError("Name must be between 1 and 25 characters")
        self._name = value
    
    @property
    def last_name(self) -> str:
        """Customer last name."""
        return self._last_name
    
    @last_name.setter
    def last_name(self, value: str) -> None:
        if len(value) < 1 or len(value) > 25:
            raise ValueError("Last name must be between 1 and 25 characters")
        self._last_name = value
    
    def validate_email(self) -> bool:
        """Validate customer email format."""
        return "@" in self._email and len(self._email) > 3
    
    def get_full_name(self) -> str:
        """Get customer full name."""
        return f"{self._name} {self._last_name}"
    
    def activate(self) -> None:
        """Activate customer account."""
        self._is_active = True
    
    def deactivate(self) -> None:
        """Deactivate customer account."""
        self._is_active = False
    
    def __str__(self) -> str:
        """Return string representation of the customer."""
        return f"Customer(id={self.id}, name={self.name}, last_name={self.last_name})"
