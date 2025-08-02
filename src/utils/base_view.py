
from rest_framework.generics import GenericAPIView
from typing import Type, Generic, TypeVar, Optional

ServiceType = TypeVar("ServiceType")
RepoType = TypeVar("RepoType")
ModelType = TypeVar("ModelType")

class BaseView(Generic[ServiceType], GenericAPIView):
    service_class: Optional[Type[ServiceType]] = None
    repository_class = None
    model_class = None

    def get_service(self) -> ServiceType:
        if not self.service_class or not self.repository_class or not self.model_class:
            raise NotImplementedError("mandatory parameters(service_class, repository_class, model_class)")
        return self.service_class(self.repository_class(self.model_class)) #type: ignore
    
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['service'] = self.get_service()
        return context