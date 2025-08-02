from abc import ABC, abstractmethod

class BaseServiceCreate(ABC):

    @abstractmethod
    def create(self, **data):
        pass