"""
Dependency injection to presentation layer of authentication micro-service.
"""
from typing import Dict, Any
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from ...Pythonapi.Infrastructure.dependency_injection import ServiceContainer
from ...Pythonapi.Application.dependency_injection import ApplicationDependencyInjection


class ApiDependencyInjection:
    """
    Dependency injection to presentation layer of authentication micro-service.
    """
    
    @staticmethod
    def add_presentation(container: ServiceContainer, configuration: Dict[str, Any] = None) -> FastAPI:
        """
        Add presentation layer services to FastAPI application.
        
        Args:
            container: Service container.
            configuration: Configuration dictionary.
            
        Returns:
            Configured FastAPI application.
        """
        # Configure application services
        container.add_application()
        
        # Create FastAPI app
        app = FastAPI(
            title="PythonAPI",
            description="Python version of MyLightERP API following DDD and Clean Architecture",
            version="1.0.0",
            docs_url="/docs",
            redoc_url="/redoc"
        )
        
        # Add CORS
        app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],  # Configure appropriately for production
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )
        
        # Include routers
        from ..Controllers.role_controller import router as role_router
        app.include_router(role_router)
        
        return app
    
    @staticmethod
    def get_role_service(container: ServiceContainer):
        """
        Get role service from container.
        
        Args:
            container: Service container.
            
        Returns:
            Role service instance.
        """
        return ApplicationDependencyInjection.get_role_service(container)
    
    @staticmethod
    def get_user_service(container: ServiceContainer):
        """
        Get user service from container.
        
        Args:
            container: Service container.
            
        Returns:
            User service instance.
        """
        return ApplicationDependencyInjection.get_user_service(container)
    
    @staticmethod
    def get_customer_service(container: ServiceContainer):
        """
        Get customer service from container.
        
        Args:
            container: Service container.
            
        Returns:
            Customer service instance.
        """
        return ApplicationDependencyInjection.get_customer_service(container)


# Extension method for ServiceContainer
def add_presentation(self: ServiceContainer, configuration: Dict[str, Any] = None) -> FastAPI:
    """
    Extension method to add presentation services to container.
    
    Args:
        self: Service container instance.
        configuration: Configuration dictionary.
        
    Returns:
        Configured FastAPI application.
    """
    return ApiDependencyInjection.add_presentation(self, configuration)


# Add extension method to ServiceContainer
ServiceContainer.add_presentation = add_presentation
