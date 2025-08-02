"""
URL configuration for app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView
from django.contrib import admin
from django.urls import path, include 
from rest_framework import routers
from debug_toolbar.toolbar import debug_toolbar_urls
from django.conf import settings


from modules.user.views import UserRegisterView
from modules.skill.views import CategoryViewSet, SkillViewSet
from modules.order.views import OrderViewSet
from modules.user.views import CustomTokenObtainPairView
from modules.user.views import UserRegisterView

router = routers.DefaultRouter()
router.register(r'category', CategoryViewSet, basename='category')
router.register(r'skill', SkillViewSet, basename='skill')
router.register(r'order', OrderViewSet, basename='order')

urlpatterns = [
    # admin
    path('admin/', admin.site.urls),

    # auth
    path('api/v1/auth/', include('djoser.urls')),
    path('api/v1/token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/v1/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # user
    path('api/v1/register/', UserRegisterView.as_view(), name='user-register'),

    # main api
    path('api/v1/', include(router.urls)),

] + debug_toolbar_urls()
