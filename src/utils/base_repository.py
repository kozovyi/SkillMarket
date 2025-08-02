from django.db import models
from django.core.exceptions import ObjectDoesNotExist
from abc import ABC, abstractmethod

class BaseRepositoryGet(ABC):
   
    @abstractmethod
    def get_all(self, raise_exception = False):
        pass
    
    @abstractmethod
    def get_by_id(self, obj_id, raise_exception = False):
        pass


class BaseRepositoryCreate(ABC):
    
    @abstractmethod
    def create(self, raise_exception = False, **kwargs):
        pass


class BaseRepositoryUpdate(ABC):

    @abstractmethod
    def update(self, obj_id, raise_exception = False, **kwargs):
        pass


class BaseRepositoryDelete(ABC):

    @abstractmethod
    def delete(self, obj_id, raise_exception = False):
        pass

    # def get_all(self):
    #     return self.model.objects.all()

    # def get_by_id(self, obj_id):
    #     try:
    #         return self.model.objects.get(id=obj_id)
    #     except ObjectDoesNotExist:
    #         return None
    
    # def create(self, **kwargs):
    #     return self.model.objects.create(**kwargs)

    # def update(self, obj_id, **kwargs):
    #     obj = self.get_by_id(obj_id)
    #     if obj:
    #         for key, value in kwargs.items():
    #             setattr(obj, key, value)
    #         obj.save()
    #         return obj
    #     return None

    # def delete(self, obj_id):
    #     obj = self.get_by_id(obj_id)
    #     if obj:
    #         obj.delete()
    #         return True
    #     return False
