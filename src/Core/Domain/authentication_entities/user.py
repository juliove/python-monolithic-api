"""
User entity that represents a user with authentication and audit information.
"""
from datetime import datetime
from typing import Optional
from uuid import UUID

from ..entities.base_entity import BaseEntity


class User(BaseEntity):
    """
    User entity that represents a user with authentication and audit information.
    """
    
    def __init__(self, id: UUID = None) -> None:
        """Initialize a new instance of User class."""
        super().__init__(id)
        self._identification: str = ""
        self._name: str = ""
        self._last_name: str = ""
        self._birth_date: Optional[datetime] = None
        self._user_name: str = ""
        self._email: str = ""
        self._password_hash: Optional[str] = None
        self._is_active: bool = True
        self._avatar: Optional[str] = None
        self._refresh_token: Optional[str] = None
        self._role_id: UUID = UUID()  # Initialize with default
    
    @property
    def identification(self) -> str:
        """User identification number or document ID."""
        return self._identification
    
    @identification.setter
    def identification(self, value: str) -> None:
        self._identification = value
    
    @property
    def name(self) -> str:
        """User first name."""
        return self._name
    
    @name.setter
    def name(self, value: str) -> None:
        self._name = value
    
    @property
    def last_name(self) -> str:
        """User last name."""
        return self._last_name
    
    @last_name.setter
    def last_name(self, value: str) -> None:
        self._last_name = value
    
    @property
    def birth_date(self) -> Optional[datetime]:
        """User birth date."""
        return self._birth_date
    
    @birth_date.setter
    def birth_date(self, value: Optional[datetime]) -> None:
        self._birth_date = value
    
    @property
    def user_name(self) -> str:
        """User name."""
        return self._user_name
    
    @user_name.setter
    def user_name(self, value: str) -> None:
        self._user_name = value
    
    @property
    def email(self) -> str:
        """User email address."""
        return self._email
    
    @email.setter
    def email(self, value: str) -> None:
        self._email = value
    
    @property
    def password_hash(self) -> Optional[str]:
        """Password hash."""
        return self._password_hash
    
    @password_hash.setter
    def password_hash(self, value: Optional[str]) -> None:
        self._password_hash = value
    
    @property
    def is_active(self) -> bool:
        """Indicates whether the user account is active or inactive."""
        return self._is_active
    
    @is_active.setter
    def is_active(self, value: bool) -> None:
        self._is_active = value
    
    @property
    def avatar(self) -> Optional[str]:
        """User avatar file name or URL."""
        return self._avatar
    
    @avatar.setter
    def avatar(self, value: Optional[str]) -> None:
        self._avatar = value
    
    @property
    def refresh_token(self) -> Optional[str]:
        """Refresh token for token renewal operations."""
        return self._refresh_token
    
    @refresh_token.setter
    def refresh_token(self, value: Optional[str]) -> None:
        self._refresh_token = value
    
    @property
    def role_id(self) -> UUID:
        """Foreign key to the associated role."""
        return self._role_id
    
    @role_id.setter
    def role_id(self, value: UUID) -> None:
        self._role_id = value
    
    def validate_email(self) -> bool:
        """Validate email format."""
        return "@" in self._email and len(self._email) > 3
    
    def set_password(self, password: str) -> None:
        """Set password hash (in real implementation, hash the password)."""
        # In real implementation: self._password_hash = hash_password(password)
        self._password_hash = f"hashed_{password}"
    
    def is_valid_password(self, password: str) -> bool:
        """Check if provided password matches stored hash."""
        # In real implementation: return verify_password(password, self._password_hash)
        return self._password_hash == f"hashed_{password}"
    
    def activate(self) -> None:
        """Activate user account."""
        self._is_active = True
    
    def deactivate(self) -> None:
        """Deactivate user account."""
        self._is_active = False
    
    def __str__(self) -> str:
        """Return string representation of the user."""
        return f"User(id={self.id}, username={self.user_name}, email={self.email})"
