from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from modules.skill.models import Skill, Category
from modules.skill.serializer import SkillSerializer, CategorySerializer
from modules.skill.permission import IsAdminOrReadOnly
from modules.skill.filters import SkillFilter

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


 