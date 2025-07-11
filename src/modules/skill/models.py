from django.db import models
from modules.user.models import User

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=50, unique=False, verbose_name = "Name", null=False, blank=False)
    description = models.CharField(max_length=400 ,unique=False, verbose_name="Description", blank=True)

    def __str__(self) -> str:
        return self.name

class Skill(models.Model):
    name = models.CharField(max_length=50, unique=False, verbose_name = "Name", null=False, blank=False)
    description = models.CharField(max_length=400 ,unique=False, verbose_name="Description", blank=True)
    price = models.FloatField(null=False, blank=False, default=0.0, verbose_name="Price")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)

    def __str__(self) -> str:
        return self.name



