from rest_framework import serializers

from modules.skill.models import Skill
from modules.skill.models import Category

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        managed = True
        verbose_name = 'Skill'
        verbose_name_plural = 'Skills'
        fields = ['name','description','category','price']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        managed = True
        verbose_name = 'Category'
        verbose_name_plural = 'Categorys'
        fields = '__all__'