from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from modules.skill.filters import SkillFilter
from modules.skill.models import Category, Skill
from modules.skill.permission import IsAdminOrReadOnly
from modules.skill.serializer import CategorySerializer, SkillSerializer


# Create your views here.
class SkillViewSet(ModelViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [IsAdminOrReadOnly,]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = SkillFilter
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'name']

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly,]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['name','description',]
    search_fields = ['name', 'description',]
    ordering_fields = ['name']


 