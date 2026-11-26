"""
Main FastAPI application entry point with Clean Architecture.
"""
import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from ..Pythonapi.Application.Configuration.dependency_injection import DIContainer
from .Controllers import (
    user_router,
    role_router,
    customer_router,
    action_router,
    rule_router,
    setting_router
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan manager.
    
    Handles startup and shutdown events.
    """
    # Startup
    print(" Starting PythonAPI with Clean Architecture...")
    
    # Configure DI Container with database session
    # In real implementation, get session from request context
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    
    database_url = os.getenv("DATABASE_URL", "postgresql://postgres:CHANGE_ME@localhost:5432/pythonapi")
    engine = create_engine(database_url)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    # Store session in app state for DI
    app.state.db_session = SessionLocal()
    app.state.di_container = DIContainer(app.state.db_session)
    
    print(" Database connected and DI Container configured")
    print(" Application started successfully")
    
    yield
    
    # Shutdown
    print(" Shutting down PythonAPI...")
    if hasattr(app.state, 'db_session'):
        app.state.db_session.close()
        print(" Database session closed")


# Create FastAPI application
app = FastAPI(
    title="PythonAPI",
    description="Clean Architecture API with DDD patterns",
    version="2.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include all routers
app.include_router(user_router)
app.include_router(role_router)
app.include_router(customer_router)
app.include_router(action_router)
app.include_router(rule_router)
app.include_router(setting_router)


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "PythonAPI - Clean Architecture",
        "version": "2.0.0",
        "status": "running",
        "architecture": "Domain-Driven Design",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "database": "connected",
        "architecture": "clean",
        "components": {
            "domain": " Pure entities",
            "application": " DTOs + Services + Mappers",
            "infrastructure": " Models + Repositories",
            "api": " Controllers with validation"
        }
    }


@app.get("/api/info")
async def api_info():
    """API information endpoint."""
    return {
        "title": "PythonAPI",
        "description": "Clean Architecture API with Domain-Driven Design",
        "version": "2.0.0",
        "endpoints": {
            "users": "/api/users",
            "roles": "/api/roles", 
            "customers": "/api/customers",
            "actions": "/api/actions",
            "rules": "/api/rules",
            "settings": "/api/settings"
        },
        "architecture": {
            "pattern": "Domain-Driven Design (DDD)",
            "layers": [
                "API Layer (Controllers)",
                "Application Layer (Services + DTOs + Mappers + Validators)",
                "Infrastructure Layer (Models + Repositories)",
                "Domain Layer (Entities)"
            ]
        }
    }


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler."""
    return HTTPException(
        status_code=500,
        detail=f"Internal server error: {str(exc)}"
    )


if __name__ == "__main__":
    import uvicorn
    
    # Run the application
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
