from rest_framework import serializers

from modules.user.models import User
from modules.user.service import UserService
from modules.user.repository import UserRepository
from utils.base_serializer import BaseSerializer

class UserRegisterSerializer(BaseSerializer, serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email','username', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        if self.service_class:
            return self.service_class.create(**validated_data)


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'balance', 'skills']

