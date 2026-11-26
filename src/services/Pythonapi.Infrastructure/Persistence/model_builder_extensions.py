"""
Extension methods for ModelBuilder to configure entity mappings from assemblies.
"""
import inspect
from typing import List, Type, Any
from sqlalchemy import Table, MetaData, Column
from sqlalchemy.orm import declarative_base

from ....Core.Domain.ientities.ientity import IEntity, IConcurrencyAware
from .inflector import underscore


class ModelBuilderExtensions:
    """
    Extension methods for ModelBuilder to configure entity mappings from assemblies.
    """
    
    @staticmethod
    def add_entity_configurations_from_assembly(model_builder: Any, assemblies: List[Any]) -> Any:
        """
        Adds entity configurations from specified assemblies to the model builder.
        
        Args:
            model_builder: The model builder instance.
            assemblies: List of assemblies (modules) to scan for entity types.
            
        Returns:
            The updated model builder.
        """
        # Get all entity types from assemblies
        entity_types = []
        
        for assembly in assemblies:
            # In Python, we scan the module for classes that implement IEntity
            for name, obj in inspect.getmembers(assembly):
                if (inspect.isclass(obj) and 
                    not inspect.isabstract(obj) and
                    obj != IEntity and
                    issubclass(obj, IEntity)):
                    entity_types.append(obj)
        
        # Configure each entity type
        for entity_type in entity_types:
            ModelBuilderExtensions._configure_entity(model_builder, entity_type)
        
        return model_builder
    
    @staticmethod
    def _configure_entity(model_builder: Any, entity_type: Type) -> None:
        """
        Configure a single entity type.
        
        Args:
            model_builder: The model builder instance.
            entity_type: The entity type to configure.
        """
        # Set table name using inflector
        table_name = underscore(entity_type.__name__).upper()
        
        # In SQLAlchemy, this would be handled in the model's __tablename__ attribute
        # But we can provide utilities for dynamic configuration
        
        # Check if entity implements IConcurrencyAware
        if issubclass(entity_type, IConcurrencyAware):
            # Configure version column for concurrency control
            # This would be handled in the model definition
            pass
    
    @staticmethod
    def create_table_name_from_entity(entity_type: Type) -> str:
        """
        Create table name from entity type using inflector.
        
        Args:
            entity_type: The entity type.
            
        Returns:
            The table name.
        """
        return underscore(entity_type.__name__).upper()
    
    @staticmethod
    def get_entity_types_from_module(module: Any) -> List[Type]:
        """
        Get all entity types from a module.
        
        Args:
            module: The module to scan.
            
        Returns:
            List of entity types.
        """
        entity_types = []
        
        for name, obj in inspect.getmembers(module):
            if (inspect.isclass(obj) and 
                not inspect.isabstract(obj) and
                obj != IEntity and
                issubclass(obj, IEntity)):
                entity_types.append(obj)
        
        return entity_types


# Utility functions for common operations
def configure_entity_table_name(entity_type: Type) -> str:
    """
    Configure table name for an entity type.
    
    Args:
        entity_type: The entity type.
        
    Returns:
        The configured table name.
    """
    return underscore(entity_type.__name__).upper()


def is_concurrency_aware(entity_type: Type) -> bool:
    """
    Check if an entity type implements IConcurrencyAware.
    
    Args:
        entity_type: The entity type to check.
        
    Returns:
        True if the entity implements IConcurrencyAware.
    """
    try:
        return issubclass(entity_type, IConcurrencyAware)
    except TypeError:
        return False
