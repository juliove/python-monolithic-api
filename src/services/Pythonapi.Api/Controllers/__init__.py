"""
API Controllers package.
"""
from .user_controller_new import router as user_router
from .role_controller import router as role_router
from .customer_controller import router as customer_router
from .action_controller import router as action_router
from .rule_controller import router as rule_router
from .setting_controller import router as setting_router

__all__ = [
    "user_router",
    "role_router", 
    "customer_router",
    "action_router",
    "rule_router",
    "setting_router"
]
