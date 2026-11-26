"""
Dependency Injection Configuration.
"""
from sqlalchemy.orm import Session
from src.services.Pythonapi.Infrastructure.Repositories.user_repository import UserRepository
from src.services.Pythonapi.Application.Services.user_service import UserService


class DIContainer:
    """Dependency Injection Container."""
    
    def __init__(self, session: Session):
        self._session = session
        self._user_repository = None
        self._user_service = None
    
    @property
    def user_repository(self) -> UserRepository:
        """Get User Repository instance."""
        if self._user_repository is None:
            self._user_repository = UserRepository(self._session)
        return self._user_repository
    
    @property
    def user_service(self) -> UserService:
        """Get User Service instance."""
        if self._user_service is None:
            self._user_service = UserService(self.user_repository)
        return self._user_service
    
    def configure_session(self, session: Session) -> None:
        """Configure new database session."""
        self._session = session
        # Reset cached instances
        self._user_repository = None
        self._user_service = None
