from django.contrib import admin
from unfold.admin import ModelAdmin

from modules.skill.models import Category, Skill

# Register your models here.

@admin.register(Skill)
class SkillAdmin(ModelAdmin):
    pass

@admin.register(Category)
class CategoryAdmin(ModelAdmin):
    pass