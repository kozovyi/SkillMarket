
from rest_framework import serializers

class BaseSerializer(serializers.ModelSerializer):
    def __init__(self, instance=None, data=..., **kwargs):
        super().__init__(instance, data, **kwargs) #type: ignore
        self.service_class = self.context["service"]

