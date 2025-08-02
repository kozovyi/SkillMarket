from typing import Optional

from utils.base_service import BaseServiceCreate
from modules.user.repository import UserRepository
from modules.user.models import User

class UserService(BaseServiceCreate):
    
    @classmethod
    def get_user_by_username(cls, username: str, raise_exception = False) -> Optional[User]:
        return UserRepository.get_user_by_username(username, raise_exception) #type: ignore
        
    @classmethod
    def create(cls, raise_exception = False, **kwargs):
        return UserRepository.create(raise_exception, **kwargs)