"""
Seed class to populate initial authentication and authorization data into the database.
"""
from typing import List, Optional
from uuid import UUID, uuid4
from datetime import datetime

from ....Core.Domain.authentication_entities.action import Action
from ....Core.Domain.authentication_entities.rule import Rule
from ....Core.Domain.authentication_entities.rule_action import RuleAction
from ....Core.Domain.authentication_entities.role import Role
from ....Core.Domain.authentication_entities.user import User
from ....Core.Domain.authentication_entities.setting import Setting
from ....context.DataContext.context_db import ContextDB


class AuthenticationSeed:
    """
    Seed class to populate initial authentication and authorization data into the database.
    """
    
    def __init__(self):
        """Initialize the seed class."""
        self._actions_list: List[Action] = []
        self._rule_list: List[Rule] = []
        self._rule_action_list: List[RuleAction] = []
        self._role: Role = Role()
        self._setting: Setting = Setting()
    
    def seed(self, context: ContextDB, password_hasher=None) -> bool:
        """
        Seeds initial authentication data (actions, rules, roles, users, and settings) into the database.
        
        Args:
            context: The database context.
            password_hasher: The password hasher service for hashing user passwords.
            
        Returns:
            True if seeding was successful, false otherwise.
        """
        try:
            # Check if database connection is available
            if not self._check_connection(context):
                return False
            
            # Seed actions
            if not context.query(Action).first():
                self._actions_list = self._action_seed_data()
                for action in self._actions_list:
                    context.add(action)
                    context.save_changes()
            
            # Seed rules
            if not context.query(Rule).first():
                self._rule_list = self._rules_seed_data()
                for rule in self._rule_list:
                    context.add(rule)
                    context.save_changes()
            
            # Seed role
            if not context.query(Role).first():
                self._role = self._role_seed_data(context)
                context.add(self._role)
                context.save_changes()
            
            # Seed user
            if not context.query(User).first():
                user_bo = self._user_seed_data(password_hasher, context)
                context.add(user_bo)
                context.save_changes()
            
            # Seed setting
            if not context.query(Setting).first():
                self._setting = self._setting_seed_data()
                context.add(self._setting)
                context.save_changes()
            
            return True
        except Exception:
            return False
    
    def _check_connection(self, context: ContextDB) -> bool:
        """
        Check if database connection is available.
        
        Args:
            context: The database context.
            
        Returns:
            True if connection is available.
        """
        try:
            # Simple connection test
            context.query(Role).count()
            return True
        except Exception:
            return False
    
    def _action_seed_data(self) -> List[Action]:
        """
        Creates the list of initial actions for seeding.
        
        Returns:
            List of action entities.
        """
        actions = [
            Action(id=uuid4(), name="Create", code="CREATE"),
            Action(id=uuid4(), name="Read", code="READ"),
            Action(id=uuid4(), name="Update", code="UPDATE"),
            Action(id=uuid4(), name="Delete", code="DELETE"),
            Action(id=uuid4(), name="List", code="LIST"),
            Action(id=uuid4(), name="Export", code="EXPORT"),
            Action(id=uuid4(), name="Import", code="IMPORT"),
            Action(id=uuid4(), name="Print", code="PRINT"),
        ]
        
        # Set audit fields
        for action in actions:
            action.created_by = "SYSTEM"
            action.created_at = datetime.utcnow()
        
        return actions
    
    def _rules_seed_data(self) -> List[Rule]:
        """
        Creates the list of initial rules for seeding.
        
        Returns:
            List of rule entities.
        """
        rules = [
            Rule(id=uuid4(), name="Users Management", code="USERS_MGMT", url="/api/users"),
            Rule(id=uuid4(), name="Roles Management", code="ROLES_MGMT", url="/api/roles"),
            Rule(id=uuid4(), name="Customers Management", code="CUSTOMERS_MGMT", url="/api/customers"),
            Rule(id=uuid4(), name="Settings Management", code="SETTINGS_MGMT", url="/api/settings"),
            Rule(id=uuid4(), name="Reports Management", code="REPORTS_MGMT", url="/api/reports"),
            Rule(id=uuid4(), name="Dashboard Access", code="DASHBOARD", url="/api/dashboard"),
        ]
        
        # Set audit fields
        for rule in rules:
            rule.created_by = "SYSTEM"
            rule.created_at = datetime.utcnow()
        
        return rules
    
    def _role_seed_data(self, context: ContextDB) -> Role:
        """
        Creates the initial admin role for seeding.
        
        Args:
            context: The database context.
            
        Returns:
            Role entity.
        """
        role = Role(id=uuid4())
        role.name = "Administrator"
        role.code = "ADMIN"
        role.is_active = True
        role.created_by = "SYSTEM"
        role.created_at = datetime.utcnow()
        
        return role
    
    def _user_seed_data(self, password_hasher, context: ContextDB) -> User:
        """
        Creates the initial admin user for seeding.
        
        Args:
            password_hasher: The password hasher service.
            context: The database context.
            
        Returns:
            User entity.
        """
        # Get admin role
        admin_role = context.query(Role).filter(Role.code == "ADMIN").first()
        
        user = User(id=uuid4())
        user.identification = "ADMIN001"
        user.name = "System"
        user.last_name = "Administrator"
        user.user_name = "admin"
        user.email = "admin@mylighterp.com"
        
        # Hash password (default: Admin123!)
        if password_hasher:
            user.password_hash = password_hasher.hash_password("Admin123!")
        else:
            # Simple hash for demonstration (in production, use proper hashing)
            user.password_hash = "hashed_Admin123!"
        
        user.is_active = True
        user.role_id = admin_role.id
        user.role = admin_role
        user.created_by = "SYSTEM"
        user.created_at = datetime.utcnow()
        
        return user
    
    def _setting_seed_data(self) -> Setting:
        """
        Creates the initial system settings for seeding.
        
        Returns:
            Setting entity.
        """
        setting = Setting(id=uuid4())
        setting.address_email_server = "smtp.gmail.com"
        setting.password_email_server = "app_password_here"
        setting.port_email_server = "587"
        setting.host_email_server = "smtp.gmail.com"
        setting.created_by = "SYSTEM"
        setting.created_at = datetime.utcnow()
        
        return setting


# Global seed instance
_seed = AuthenticationSeed()


def seed_database(context: ContextDB, password_hasher=None) -> bool:
    """
    Seed the database with initial data.
    
    Args:
        context: The database context.
        password_hasher: The password hasher service.
        
    Returns:
        True if seeding was successful.
    """
    return _seed.seed(context, password_hasher)


def create_default_actions() -> List[Action]:
    """Create default system actions."""
    return _seed._action_seed_data()


def create_default_rules() -> List[Rule]:
    """Create default system rules."""
    return _seed._rules_seed_data()


def create_admin_role() -> Role:
    """Create default admin role."""
    return _seed._role_seed_data(None)


def create_admin_user(password_hasher=None) -> User:
    """Create default admin user."""
    return _seed._user_seed_data(password_hasher, None)


def create_default_settings() -> Setting:
    """Create default system settings."""
    return _seed._setting_seed_data()
