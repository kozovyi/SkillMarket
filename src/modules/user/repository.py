from typing import Optional
from django.db import models

from modules.user.models import User
from modules.user.exception import UserNotFound
from utils.base_repository import BaseRepository
from modules.user.models import User

class UserRepository(BaseRepository):

    def __init__(self, model: User):
        super().__init__(model)
        self.model: User = model #type: ignore
    
    def get_user_by_username(self, username: str, exception:bool = True) -> Optional[User]:
        try:
            return User.objects.get(username=username)
        except User.DoesNotExist:
            if not exception:
                return None
            raise UserNotFound
                               
    def create(self, **kwargs):
        return self.model.objects.create_user(**kwargs) 
