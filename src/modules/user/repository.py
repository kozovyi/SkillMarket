from typing import Optional
from django.contrib.auth import get_user_model
from utils.base_repository import BaseRepository
from modules.user.exception import UserNotFound
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from django.contrib.auth.models import AbstractUser
    User = AbstractUser
else:
    User = get_user_model()

class UserRepository(BaseRepository[User]):
    model = User
    
    @classmethod
    def get_by_username(cls, username: str, raise_exception: bool = True) -> Optional[User]:
        try:
            return cls.model.objects.get(username=username)
        except cls.model.DoesNotExist:
            if raise_exception:
                raise UserNotFound(f"User with username '{username}' not found")
            return None

        cls.model.objects.raw('SELECT * FROM user_user')
    @classmethod
    def create(cls, **kwargs) -> User:
        return cls.model.objects.create_user(**kwargs)
