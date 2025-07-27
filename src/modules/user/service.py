from typing import Optional

from modules.user.repository import UserRepository
from modules.user.models import User
from utils.base_service import BaseService

class UserService(BaseService):
    
    def __init__(self, repository: UserRepository):
        super().__init__(repository)
        self.reposiroty: UserRepository = repository
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        return self.reposiroty.get_user_by_username(username)
        