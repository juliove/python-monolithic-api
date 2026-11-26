"""
Application services dependency injection.
"""
from typing import Dict, Type, Any
from uuid import UUID

from ....Pythonapi.Infrastructure.dependency_injection import ServiceContainer
from ..IServices.irole_service import IRoleService
from ..IServices.iuser_bo_service import IUserBOService
from ..Service.role_service import RoleService
from ..Service.user_bo_service import UserBOService
from ..Mapping.mapper import Mapper


class ApplicationDependencyInjection:
    """
    Application services dependency injection.
    """
    
    @staticmethod
    def add_application_services(container: ServiceContainer) -> ServiceContainer:
        """
        Configures and registers application services with the dependency injection container.
        
        Args:
            container: Service container to register services.
            
        Returns:
            The service container for chaining.
        """
        # Register mapper as singleton
        container._services[Mapper] = lambda: Mapper()
        
        # Register application services
        container._services[IRoleService] = lambda: RoleService(
            container.get_service(type('IRoleRepository')),
            container.get_service(Mapper)
        )
        
        container._services[IUserBOService] = lambda: UserBOService(
            container.get_service(type('IUserBORepository')),
            container.get_service(Mapper)
        )
        
        return container
    
    @staticmethod
    def get_role_service(container: ServiceContainer) -> IRoleService:
        """
        Get role service from container.
        
        Args:
            container: Service container.
            
        Returns:
            Role service instance.
        """
        return container.get_service(IRoleService)
    
    @staticmethod
    def get_user_service(container: ServiceContainer) -> IUserBOService:
        """
        Get user service from container.
        
        Returns:
            User service instance.
        """
        return container.get_service(IUserBOService)
    
    @staticmethod
    def get_mapper(container: ServiceContainer) -> Mapper:
        """
        Get mapper from container.
        
        Args:
            container: Service container.
            
        Returns:
            Mapper instance.
        """
        return container.get_service(Mapper)


# Extension methods for ServiceContainer
def add_application(self: ServiceContainer) -> ServiceContainer:
    """
    Extension method to add application services to container.
    
    Args:
        self: Service container instance.
        
    Returns:
        Updated service container.
    """
    return ApplicationDependencyInjection.add_application_services(self)


# Add the extension method to ServiceContainer class
ServiceContainer.add_application = add_application
