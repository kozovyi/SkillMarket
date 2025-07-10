from rest_framework import serializers

from modules.user.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        managed = True
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        fields = '__all__'
