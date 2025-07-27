from rest_framework import serializers

from modules.skill.models import Skill
from modules.skill.models import Category

class SkillSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Skill
        managed = True
        verbose_name = 'Skill'
        verbose_name_plural = 'Skills'
        fields = ['id', 'name', 'price', 'category_name']
        depth = 0

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        managed = True
        verbose_name = 'Category'
        verbose_name_plural = 'Categorys'
        fields = '__all__'