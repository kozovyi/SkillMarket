from django.db import models
from django.contrib.auth import get_user_model
from modules.skill.models import Skill
from modules.order.enum import OrderStatus


# Create your models here.

class Order(models.Model):
    customer = models.ForeignKey(get_user_model(), null=True, on_delete=models.SET_NULL, related_name="orders") # type: ignore
    executant = models.ForeignKey(get_user_model(), null=True, on_delete=models.SET_NULL, related_name="executed_orders") # type: ignore
    status = models.CharField(choices=OrderStatus, default=OrderStatus.planned) # type: ignore
    order_create = models.DateTimeField(auto_now_add=True)
    skill = models.ForeignKey(to=Skill, on_delete=models.SET_NULL, null=True, blank=False)