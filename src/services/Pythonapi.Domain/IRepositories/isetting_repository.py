"""
Repository interface to manage the Setting information.
"""
from typing import Optional
from uuid import UUID

from ....Core.Domain.irepository.irepository import IRepository
from ....Core.Domain.authentication_entities.setting import Setting


class ISettingRepository(IRepository[Setting]):
    """
    Repository interface to manage the Setting information.
    """
    
    async def get_unique(self) -> Optional[Setting]:
        """
        Get setting.
        
        Returns:
            Setting values.
        """
        pass
