from abc import ABC, abstractmethod
from typing import List, Optional, Any, Generic, TypeVar
from typing import Type
from django.db import models

ModelType = TypeVar('ModelType', bound=models.Model)

class BaseRepository(ABC, Generic[ModelType]):
    model: Type[ModelType]
    
    @classmethod
    def get_all(cls) -> List[ModelType]:
        return list(cls.model.objects.all())
    
    @classmethod
    def get_by_id(cls, obj_id: int, raise_exception: bool = True) -> Optional[ModelType]:
        try:
            return cls.model.objects.get(id=obj_id)
        except cls.model.DoesNotExist:
            if raise_exception:
                raise
            return None
    
    @classmethod
    def create(cls, **kwargs) -> ModelType:
        return cls.model.objects.create(**kwargs)
    
    @classmethod
    def update(cls, obj_id: int, **kwargs) -> Optional[ModelType]:
        obj = cls.get_by_id(obj_id)
        if obj:
            for key, value in kwargs.items():
                setattr(obj, key, value)
            obj.save()
        return obj
    
    @classmethod
    def delete(cls, obj_id: int) -> bool:
        obj = cls.get_by_id(obj_id, raise_exception=False)
        if obj:
            obj.delete()
            return True
        return False
