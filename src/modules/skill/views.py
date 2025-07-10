from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from modules.skill.models import Skill
from modules.skill.models import Category
from modules.skill.serializer import SkillSerializer
from modules.skill.serializer import CategorySerializer

# Create your views here.
class SkillViewSet(ModelViewSet):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer

class CategoryViewSet(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer