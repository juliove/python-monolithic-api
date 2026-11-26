"""
Rule entity representing a rule in the system.
"""
from typing import Optional, List
from uuid import UUID

from ..entities.base_entity import BaseEntity


class Rule(BaseEntity):
    """
    Rule entity representing a rule in the system.
    """
    
    def __init__(self, id: UUID = None) -> None:
        """Initialize a new instance of Rule class."""
        super().__init__(id)
        self._name: str = ""
        self._code: str = ""
        self._url: str = ""
        self._rule_actions: Optional[List['RuleAction']] = None
    
    @property
    def name(self) -> str:
        """Rule name."""
        return self._name
    
    @name.setter
    def name(self, value: str) -> None:
        self._name = value
    
    @property
    def code(self) -> str:
        """Rule code."""
        return self._code
    
    @code.setter
    def code(self, value: str) -> None:
        self._code = value
    
    @property
    def url(self) -> str:
        """Rule URL."""
        return self._url
    
    @url.setter
    def url(self, value: str) -> None:
        self._url = value
    
    def activate(self) -> None:
        """Activate rule."""
        self._is_active = True
    
    def deactivate(self) -> None:
        """Deactivate rule."""
        self._is_active = False
    
    def is_applicable(self, user_role: str, action_code: str) -> bool:
        """Check if rule applies to user role and action."""
        # In real implementation, check rule_actions for applicability
        return True  # Simplified for example
    
    def __str__(self) -> str:
        """Return string representation of the rule."""
        return f"Rule(id={self.id}, name={self.name}, code={self.code}, url={self.url})"
