
from rest_framework import serializers

class BaseSerializer(serializers.ModelSerializer):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs) #type: ignore
        self.service_class = self.context.get("service",None)

