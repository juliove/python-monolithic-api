"""
User DTO Validators.
"""
import re
from typing import List
from src.services.Pythonapi.Application.DTOs.user_dto import UserCreateDTO, UserUpdateDTO


class UserValidator:
    """Validator for User DTOs."""
    
    @staticmethod
    def validate_create_dto(user_dto: UserCreateDTO) -> List[str]:
        """Validate UserCreateDTO and return list of errors."""
        errors = []
        
        # Name validation
        if not user_dto.name or len(user_dto.name.strip()) < 2:
            errors.append("Name must be at least 2 characters")
        elif len(user_dto.name) > 100:
            errors.append("Name cannot exceed 100 characters")
        
        # Email validation
        if not user_dto.email:
            errors.append("Email is required")
        elif not UserValidator._is_valid_email(user_dto.email):
            errors.append("Invalid email format")
        elif len(user_dto.email) > 255:
            errors.append("Email cannot exceed 255 characters")
        
        # Password validation
        if not user_dto.password:
            errors.append("Password is required")
        elif len(user_dto.password) < 8:
            errors.append("Password must be at least 8 characters")
        elif len(user_dto.password) > 255:
            errors.append("Password cannot exceed 255 characters")
        
        # Identification validation
        if not user_dto.identification:
            errors.append("Identification is required")
        elif len(user_dto.identification) > 50:
            errors.append("Identification cannot exceed 50 characters")
        
        # Last name validation
        if not user_dto.last_name or len(user_dto.last_name.strip()) < 2:
            errors.append("Last name must be at least 2 characters")
        elif len(user_dto.last_name) > 100:
            errors.append("Last name cannot exceed 100 characters")
        
        # Role ID validation
        if not user_dto.role_id:
            errors.append("Role ID is required")
        
        return errors
    
    @staticmethod
    def validate_update_dto(user_dto: UserUpdateDTO) -> List[str]:
        """Validate UserUpdateDTO and return list of errors."""
        errors = []
        
        # Name validation (optional)
        if user_dto.name is not None:
            if len(user_dto.name.strip()) < 2:
                errors.append("Name must be at least 2 characters")
            elif len(user_dto.name) > 100:
                errors.append("Name cannot exceed 100 characters")
        
        # Email validation (optional)
        if user_dto.email is not None:
            if not UserValidator._is_valid_email(user_dto.email):
                errors.append("Invalid email format")
            elif len(user_dto.email) > 255:
                errors.append("Email cannot exceed 255 characters")
        
        # Last name validation (optional)
        if user_dto.last_name is not None:
            if len(user_dto.last_name.strip()) < 2:
                errors.append("Last name must be at least 2 characters")
            elif len(user_dto.last_name) > 100:
                errors.append("Last name cannot exceed 100 characters")
        
        return errors
    
    @staticmethod
    def _is_valid_email(email: str) -> bool:
        """Check if email has valid format."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
