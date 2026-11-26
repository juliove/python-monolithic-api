"""
Entity Framework Core database context for application.
Manages database connections, entity configurations, and data operations.
"""
from typing import Optional
from uuid import UUID

from sqlalchemy.orm import Session
from sqlalchemy import event

from .auditable import Auditable, ScopedSession
from ...Core.Application.Database.Models.user_model import UserModel
from ...Core.Application.Database.Models.role_model import RoleModel
from ...Core.Domain.authentication_entities.customer import Customer
from ...Core.Domain.authentication_entities.action import Action
from ...Core.Domain.authentication_entities.rule import Rule
from ...Core.Domain.authentication_entities.rule_action import RuleAction
from ...Core.Domain.authentication_entities.setting import Setting


class ContextDB(Auditable):
    """
    Entity Framework Core database context for application.
    Manages database connections, entity configurations, and data operations.
    """
    
    def __init__(self, session: Session = None, current_user_id: UUID = None):
        """
        Initialize a new instance of ContextDB class.
        
        Args:
            session: Database session
            current_user_id: Current authenticated user ID
        """
        super().__init__(session, current_user_id)
        self._session = session or ScopedSession()
        
        # Configure lazy loading
        if hasattr(self._session, 'configure'):
            self._session.configure(expire_on_commit=False)
    
    # DbSets equivalent properties
    @property
    def customer(self):
        """Gets or sets DbSet for Customer entities."""
        return self._session.query(Customer)
    
    @property
    def rule_action(self):
        """Gets or sets DbSet for RuleAction entities."""
        return self._session.query(RuleAction)
    
    @property
    def action(self):
        """Gets or sets DbSet for Action entities."""
        return self._session.query(Action)
    
    @property
    def rule(self):
        """Gets or sets DbSet for Rule entities."""
        return self._session.query(Rule)
    
    @property
    def setting(self):
        """Gets or sets DbSet for Setting entities."""
        return self._session.query(Setting)
    
    @property
    def users(self):
        """Gets or sets DbSet for User entities."""
        return self._session.query(UserModel)
    
    @property
    def roles(self):
        """Gets or sets DbSet for Role entities."""
        return self._session.query(RoleModel)
    
    def configure_model_relationships(self):
        """
        Configures model relationships and entity mappings for database context.
        This method should be called after creating the session.
        """
        # This would be implemented using SQLAlchemy event listeners or mappings
        # For now, the relationships are defined in the model classes
        pass
    
    def configure_database_options(self):
        """
        Configures database connection options.
        """
        # Database options are configured during engine creation
        pass
    
    def add(self, entity):
        """
        Add an entity to the context.
        
        Args:
            entity: Entity to add
        """
        self._session.add(entity)
    
    def delete(self, entity):
        """
        Delete an entity from the context.
        
        Args:
            entity: Entity to delete
        """
        self._session.delete(entity)
    
    def query(self, entity_class):
        """
        Create a query for the specified entity class.
        
        Args:
            entity_class: The entity class to query
            
        Returns:
            Query object for the entity
        """
        return self._session.query(entity_class)
    
    def refresh(self, entity):
        """
        Refresh an entity from the database.
        
        Args:
            entity: Entity to refresh
        """
        self._session.refresh(entity)
    
    def rollback(self):
        """Rollback the current transaction."""
        self._session.rollback()
    
    def close(self):
        """Close the session."""
        self._session.close()
