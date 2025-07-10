from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from modules.user.serializer import UserSerializer
from modules.user.models import User

# Create your views here.

class UserViewSet(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

