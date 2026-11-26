"""
Repository class to Role.
"""
from typing import List, Optional
from uuid import UUID
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_

from ....Core.Domain.authentication_entities.role import Role
from ....Core.Domain.authentication_entities.rule_action import RuleAction
from ....Core.Domain.authentication_entities.user import User
from ....Pythonapi.Domain.IRepositories.irole_repository import IRoleRepository
from ....context.DataContext.context_db import ContextDB
from .repository import Repository


class RoleRepository(Repository[Role], IRoleRepository):
    """
    Repository class to Role.
    """
    
    def __init__(self, context: ContextDB):
        """
        RoleRepository constructor.
        
        Args:
            context: Database context.
        """
        super().__init__(context, Role)
        self._context = context
        self._entity_class = Role
    
    async def get(self, id: UUID) -> Role:
        """
        Get a role with relationships.
        
        Args:
            id: Role identifier.
            
        Returns:
            A Role with relationships loaded.
        """
        try:
            entity = self._context.query(Role).options(
                joinedload(Role.rule_actions).joinedload(RuleAction.rule),
                joinedload(Role.rule_actions).joinedload(RuleAction.action),
                joinedload(Role.users)
            ).filter(Role.id == id).first()
            
            if entity is None:
                raise KeyError(f"Role with id '{id}' was not found.")
            
            return entity
        except SQLAlchemyError as ex:
            self._context.rollback()
            raise
    
    async def get_paginated(self, page_size: int, page_index: int, filter: str, is_active: Optional[bool] = None) -> List[Role]:
        """
        Gets roles by page.
        
        Args:
            page_size: Page size.
            page_index: Page index.
            filter: The filter to search.
            is_active: Indicates if role is active (optional).
            
        Returns:
            Roles list according to the page.
        """
        try:
            query = self._context.query(Role)
            
            # Apply filter if provided
            if filter and filter.strip():
                query = query.filter(
                    or_(
                        Role.name.ilike(f"%{filter}%"),
                        Role.code.ilike(f"%{filter}%")
                    )
                )
            
            # Apply active filter if provided
            if is_active is not None:
                query = query.filter(Role.is_active == is_active)
            
            # Apply pagination
            offset = page_index * page_size
            return query.offset(offset).limit(page_size).all()
        except SQLAlchemyError as ex:
            self._context.rollback()
            raise
    
    async def get_by_role_name(self, role_name: str) -> Optional[Role]:
        """
        Gets a role by name.
        
        Args:
            role_name: Role name to search.
            
        Returns:
            Role entity if found, null otherwise.
        """
        try:
            return self._context.query(Role).filter(Role.name == role_name).first()
        except SQLAlchemyError as ex:
            self._context.rollback()
            raise
    
    async def get_by_role_code(self, role_code: str) -> Optional[Role]:
        """
        Gets a role by code.
        
        Args:
            role_code: Role code.
            
        Returns:
            Role entity if found, null otherwise.
        """
        try:
            return self._context.query(Role).filter(Role.code == role_code).first()
        except SQLAlchemyError as ex:
            self._context.rollback()
            raise
