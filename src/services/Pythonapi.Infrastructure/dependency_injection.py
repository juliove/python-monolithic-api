"""
Class to configure the Infrastructure services.
"""
import os
from typing import Optional
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool

from ....context.DataContext.auditable import ScopedSession, Base
from ....context.DataContext.context_db import ContextDB
from ..Repositories.role_repository import RoleRepository
from ..Repositories.user_bo_repository import UserBORepository
from ....Core.Domain.irepository.irepository import IRepository
from ....Core.Domain.entities.base_entity import BaseEntity


class ServiceContainer:
    """
    Simple dependency injection container for infrastructure services.
    """
    
    def __init__(self):
        """Initialize the service container."""
        self._services = {}
        self._session_factory = None
        self._is_test = False
    
    def add_infrastructure(self, configuration: dict = None, is_test: bool = False) -> 'ServiceContainer':
        """
        Adds infrastructure services to the dependency injection container.
        
        Args:
            configuration: Configuration parameters.
            is_test: Indicates if the project is being run for testing.
            
        Returns:
            The service container for chaining.
        """
        self._is_test = is_test
        self.add_persistence(configuration or {}, is_test)
        return self
    
    def add_persistence(self, configuration: dict, is_test: bool = False) -> 'ServiceContainer':
        """
        Adds persistence services to the dependency injection container.
        
        Args:
            configuration: Configuration parameters.
            is_test: Indicates if the project is being run for testing.
            
        Returns:
            The service container for chaining.
        """
        # Configure database context
        if is_test:
            database_url = "sqlite:///:memory:"
            engine = create_engine(
                database_url,
                connect_args={"check_same_thread": False},
                poolclass=StaticPool,
                echo=False
            )
        else:
            database_url = configuration.get("DATABASE_URL", os.getenv("DATABASE_URL", "sqlite:///./mylighterp.db"))
            if database_url.startswith("sqlite"):
                engine = create_engine(
                    database_url,
                    connect_args={"check_same_thread": False},
                    poolclass=StaticPool,
                    echo=True
                )
            else:
                engine = create_engine(database_url, echo=True)
        
        # Create session factory
        self._session_factory = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        
        # Create tables
        Base.metadata.create_all(bind=engine)
        
        # Register repositories
        self._services[IRoleRepository] = lambda: RoleRepository(self._get_context())
        self._services[IUserBORepository] = lambda: UserBORepository(self._get_context())
        
        return self
    
    def _get_context(self) -> ContextDB:
        """Get a new database context."""
        session = self._session_factory()
        return ContextDB(session=session)
    
    def get_service(self, service_type: type):
        """
        Get a service from the container.
        
        Args:
            service_type: The service type to retrieve.
            
        Returns:
            The service instance.
        """
        if service_type in self._services:
            return self._services[service_type]()
        raise KeyError(f"Service {service_type} not registered")
    
    def get_session(self) -> Session:
        """
        Get a database session.
        
        Returns:
            Database session.
        """
        return self._session_factory()


# Global container instance
_container = None


def get_container() -> ServiceContainer:
    """
    Get the global service container.
    
    Returns:
        The service container instance.
    """
    global _container
    if _container is None:
        _container = ServiceContainer()
    return _container


def configure_infrastructure(configuration: dict = None, is_test: bool = False) -> ServiceContainer:
    """
    Configure infrastructure services.
    
    Args:
        configuration: Configuration parameters.
        is_test: Indicates if the project is being run for testing.
        
    Returns:
        Configured service container.
    """
    container = get_container()
    return container.add_infrastructure(configuration, is_test)


def get_db_session() -> Session:
    """
    Get a database session from the container.
    
    Returns:
        Database session.
    """
    return get_container().get_session()


def get_role_repository() -> IRoleRepository:
    """
    Get role repository from the container.
    
    Returns:
        Role repository instance.
    """
    return get_container().get_service(IRoleRepository)


def get_user_repository() -> IUserBORepository:
    """
    Get user repository from the container.
    
    Returns:
        User repository instance.
    """
    return get_container().get_service(IUserBORepository)
