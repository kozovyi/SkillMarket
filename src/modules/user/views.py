from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from modules.user.serializer import RegisterUserSerializer
from modules.user.models import User

# Create your views here.

class UserRegisterViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = RegisterUserSerializer



