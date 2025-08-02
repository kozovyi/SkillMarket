from typing import Optional
from django.contrib.auth import get_user_model

from modules.user.exception import UserNotFound
from utils.base_repository import BaseRepositoryCreate
from utils.base_repository import BaseRepositoryCreate

class UserRepository(BaseRepositoryCreate):

    user_model = get_user_model()

    @classmethod
    def get_user_by_username(cls, username: str, raise_exception:bool = True):
        try:
            return cls.user_model.objects.get(username=username)
        except  cls.user_model.DoesNotExist:
            if not raise_exception:
                return None
            raise UserNotFound
    
    @classmethod                     
    def create(cls, raise_exception = False, **kwargs):
        return  cls.user_model.objects.create_user(**kwargs) 
