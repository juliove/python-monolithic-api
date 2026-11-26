"""
Setting entity representing system configuration settings.
"""
from typing import Optional
from uuid import UUID

from ..entities.base_entity import BaseEntity


class Setting(BaseEntity):
    """
    Setting entity representing system configuration settings.
    """
    
    def __init__(self, id: UUID = None) -> None:
        """Initialize a new instance of Setting class."""
        super().__init__(id)
        self._address_email_server: str = ""
        self._password_email_server: str = ""
        self._port_email_server: str = ""
        self._host_email_server: str = ""
    
    @property
    def address_email_server(self) -> str:
        """Email server address."""
        return self._address_email_server
    
    @address_email_server.setter
    def address_email_server(self, value: str) -> None:
        if len(value) > 100:
            raise ValueError("Address email server cannot exceed 100 characters")
        self._address_email_server = value
    
    @property
    def password_email_server(self) -> str:
        """Email server password."""
        return self._password_email_server
    
    @password_email_server.setter
    def password_email_server(self, value: str) -> None:
        if len(value) > 50:
            raise ValueError("Password email server cannot exceed 50 characters")
        self._password_email_server = value
    
    @property
    def port_email_server(self) -> str:
        """Email server port."""
        return self._port_email_server
    
    @port_email_server.setter
    def port_email_server(self, value: str) -> None:
        if len(value) > 4:
            raise ValueError("Port email server cannot exceed 4 characters")
        self._port_email_server = value
    
    @property
    def host_email_server(self) -> str:
        """Email server host."""
        return self._host_email_server
    
    @host_email_server.setter
    def host_email_server(self, value: str) -> None:
        if len(value) > 50:
            raise ValueError("Host email server cannot exceed 50 characters")
        self._host_email_server = value
    
    def validate_email_config(self) -> bool:
        """Validate email server configuration."""
        return (
            self._address_email_server and
            self._password_email_server and
            self._port_email_server and
            self._host_email_server
        )
    
    def get_email_server_config(self) -> dict:
        """Get email server configuration as dictionary."""
        return {
            "address": self._address_email_server,
            "password": self._password_email_server,
            "port": self._port_email_server,
            "host": self._host_email_server
        }
    
    def __str__(self) -> str:
        """Return string representation of the setting."""
        return f"Setting(id={self.id}, host={self.host_email_server})"
