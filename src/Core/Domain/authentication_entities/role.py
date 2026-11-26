"""
Role entity representing an authorization role.
"""
from datetime import datetime
from typing import Optional, List
from uuid import UUID

from ..entities.base_entity import BaseEntity


class Role(BaseEntity):
    """
    Role entity representing an authorization role.
    """
    
    def __init__(self, id: UUID = None) -> None:
        """Initialize a new instance of the Role class."""
        super().__init__(id)
        self._name: str = ""
        self._code: str = ""
        self._is_active: bool = True
        self._users: Optional[List['User']] = None
        self._rule_actions: Optional[List['RuleAction']] = None
    
    @property
    def name(self) -> str:
        """Role name."""
        return self._name
    
    @name.setter
    def name(self, value: str) -> None:
        self._name = value
    
    @property
    def code(self) -> str:
        """Role code or identifier."""
        return self._code
    
    @code.setter
    def code(self, value: str) -> None:
        self._code = value
    
    @property
    def is_active(self) -> bool:
        """Indicates whether the role is active or inactive."""
        return self._is_active
    
    @is_active.setter
    def is_active(self, value: bool) -> None:
        self._is_active = value
    
    def activate(self) -> None:
        """Activate role."""
        self._is_active = True
    
    def deactivate(self) -> None:
        """Deactivate role."""
        self._is_active = False
    
    def has_permission(self, action_code: str) -> bool:
        """Check if role has permission for specific action."""
        # In real implementation, check rule_actions for permission
        return True  # Simplified for example
    
    def __str__(self) -> str:
        """Return string representation of the role."""
        return f"Role(id={self.id}, name={self.name}, code={self.code})"
