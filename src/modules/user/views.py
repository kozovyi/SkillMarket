from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken
from rest_framework.permissions import IsAdminUser, AllowAny
from rest_framework.viewsets import generics
from typing import cast


from modules.user.serializer import UserRegisterSerializer
from modules.user.models import User
from modules.user.service import UserService
from modules.user.serializer import UserProfileSerializer
from modules.user.repository import UserRepository
from utils.base_view import BaseView


# Create your views here.

class UserRegisterView(BaseView, generics.CreateAPIView):
    repository_class = UserRepository
    service_class = UserService
    model_class = User

    queryset = User.objects.all()
    serializer_class = UserRegisterSerializer
    permission_classes = [AllowAny,]
    http_method_names = ['post']
    
 
class CustomTokenObtainPairView(BaseView[UserService], TokenObtainPairView):
    repository_class = UserRepository
    service_class = UserService
    model_class = User

    serializer_class = TokenObtainPairSerializer
    permission_classes = [AllowAny,]

    def post(self, request, *args, **kwargs):
        try:
            response = super().post(request, *args, **kwargs)
        except TokenError as e:
            raise InvalidToken(e.args[0])
        
        if response.data is not None:
            username = request.data.get('username') #type: ignore
            if username:
                if user := self.get_service().get_user_by_username(username):
                    serialized_user = UserProfileSerializer(user)
                    response.data['user'] = serialized_user.data

        return response
        
            




