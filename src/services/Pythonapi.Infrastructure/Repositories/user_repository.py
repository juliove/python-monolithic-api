"""
User Repository Implementation.
"""
from typing import Optional, List
from sqlalchemy.orm import Session
from uuid import UUID

from src.Core.Domain.authentication_entities.user import User
from src.services.Pythonapi.Infrastructure.Database.Models.user_model import UserModel
from src.services.Pythonapi.Infrastructure.Repositories.base_repository import BaseRepository


class UserRepository(BaseRepository[User]):
    """Repository for User persistence operations."""
    
    def __init__(self, session: Session):
        super().__init__(session, UserModel)
    
    def save(self, user: User) -> User:
        """Save user to database."""
        model = UserModel.from_domain(user)
        self._session.add(model)
        self._session.commit()
        self._session.refresh(model)
        return model.to_domain()
    
    def find_by_id(self, user_id: UUID) -> Optional[User]:
        """Find user by ID."""
        model = self._session.query(UserModel).filter(UserModel.id == user_id).first()
        return model.to_domain() if model else None
    
    def find_by_email(self, email: str) -> Optional[User]:
        """Find user by email."""
        model = self._session.query(UserModel).filter(UserModel.email == email).first()
        return model.to_domain() if model else None
    
    def find_by_username(self, username: str) -> Optional[User]:
        """Find user by username."""
        model = self._session.query(UserModel).filter(UserModel.user_name == username).first()
        return model.to_domain() if model else None
    
    def find_all(self) -> List[User]:
        """Find all users."""
        models = self._session.query(UserModel).all()
        return [model.to_domain() for model in models]
    
    def find_active_users(self) -> List[User]:
        """Find all active users."""
        models = self._session.query(UserModel).filter(UserModel.is_active == True).all()
        return [model.to_domain() for model in models]
    
    def update(self, user: User) -> User:
        """Update existing user."""
        model = self._session.query(UserModel).filter(UserModel.id == user.id).first()
        if model:
            model.identification = user.identification
            model.name = user.name
            model.last_name = user.last_name
            model.birth_date = user.birth_date
            model.user_name = user.user_name
            model.email = user.email
            model.password_hash = user.password_hash
            model.is_active = user.is_active
            model.avatar = user.avatar
            model.refresh_token = user.refresh_token
            model.role_id = user.role_id
            model.updated_by = user.updated_by
            self._session.commit()
            self._session.refresh(model)
            return model.to_domain()
        return None
    
    def delete(self, user_id: UUID) -> bool:
        """Delete user by ID."""
        model = self._session.query(UserModel).filter(UserModel.id == user_id).first()
        if model:
            self._session.delete(model)
            self._session.commit()
            return True
        return False
