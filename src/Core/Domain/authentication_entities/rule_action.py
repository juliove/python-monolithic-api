"""
RuleAction entity representing a relationship between Rule and Action (many-to-many).
"""
from typing import Optional, TYPE_CHECKING
from uuid import UUID

from ..entities.base_entity import BaseEntity

if TYPE_CHECKING:
    from .rule import Rule
    from .action import Action


class RuleAction(BaseEntity):
    """
    RuleAction entity representing a relationship between Rule and Action.
    """
    
    def __init__(self, id: UUID = None) -> None:
        """Initialize a new instance of RuleAction class."""
        super().__init__(id)
        self._rule_id: UUID = UUID()  # Initialize with default
        self._action_id: UUID = UUID()  # Initialize with default
        self._rule: Optional['Rule'] = None
        self._action: Optional['Action'] = None
    
    @property
    def rule_id(self) -> UUID:
        """Foreign key to the associated rule."""
        return self._rule_id
    
    @rule_id.setter
    def rule_id(self, value: UUID) -> None:
        self._rule_id = value
    
    @property
    def action_id(self) -> UUID:
        """Foreign key to the associated action."""
        return self._action_id
    
    @action_id.setter
    def action_id(self, value: UUID) -> None:
        self._action_id = value
    
    @property
    def rule(self) -> Optional['Rule']:
        """The rule associated with this rule action."""
        return self._rule
    
    @rule.setter
    def rule(self, value: Optional['Rule']) -> None:
        self._rule = value
        if value:
            self._rule_id = value.id
    
    def is_active_for_user(self, user_role: str) -> bool:
        """Check if rule action is active for user role."""
        # In real implementation, check if user role has access
        return self._is_active
    
    def grant_access(self) -> None:
        """Grant access for this rule action."""
        self._is_active = True
    
    def revoke_access(self) -> None:
        """Revoke access for this rule action."""
        self._is_active = False
    
    def __str__(self) -> str:
        """Return string representation of the rule action."""
        return f"RuleAction(id={self.id}, rule_id={self.rule_id}, action_id={self.action_id})"
