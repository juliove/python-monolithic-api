"""
Action entity representing an action in the system.
"""
from typing import Optional, List
from uuid import UUID

from ..entities.base_entity import BaseEntity


class Action(BaseEntity):
    """
    Action entity representing an action in the system.
    """
    
    def __init__(self, id: UUID = None) -> None:
        """Initialize a new instance of Action class."""
        super().__init__(id)
        self._name: str = ""
        self._code: str = ""
        self._rule_actions: Optional[List['RuleAction']] = None
    
    @property
    def name(self) -> str:
        """Action name."""
        return self._name
    
    @name.setter
    def name(self, value: str) -> None:
        if not value or len(value.strip()) == 0:
            raise ValueError("Name is required")
        self._name = value
    
    @property
    def code(self) -> str:
        """Action code."""
        return self._code
    
    @code.setter
    def code(self, value: str) -> None:
        if not value or len(value.strip()) == 0:
            raise ValueError("Code is required")
        self._code = value
    
    def activate(self) -> None:
        """Activate action."""
        self._is_active = True
    
    def deactivate(self) -> None:
        """Deactivate action."""
        self._is_active = False
    
    def has_permission(self, user_role: str) -> bool:
        """Check if user role has permission for this action."""
        # In real implementation, check rule_actions for permission
        return True  # Simplified for example
    
    def __str__(self) -> str:
        """Return string representation of the action."""
        return f"Action(id={self.id}, name={self.name}, code={self.code})"
