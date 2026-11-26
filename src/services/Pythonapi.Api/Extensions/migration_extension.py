"""
Migration extension for database migrations.
"""
from typing import Any
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from ....context.DataContext.auditable import Base
from ....context.DataContext.context_db import ContextDB


class MigrationExtension:
    """
    Applies pending migrations to the audit database.
    """
    
    @staticmethod
    def apply_migrations(app: Any) -> None:
        """
        Applies pending migrations to the audit database.
        
        Args:
            app: The application builder.
        """
        # In Python with SQLAlchemy, migrations are typically handled differently
        # We would use Alembic for database migrations
        # For now, we'll create tables directly
        
        # Get database URL from configuration
        database_url = getattr(app, 'database_url', 'sqlite:///./mylighterp.db')
        
        # Create engine
        engine = create_engine(database_url)
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        
        print("Database migrations applied successfully")


def apply_migrations(app: Any) -> None:
    """
    Extension function to apply migrations.
    
    Args:
        app: The application builder.
    """
    MigrationExtension.apply_migrations(app)
