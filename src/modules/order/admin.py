from django.contrib import admin
from unfold.admin import ModelAdmin

from modules.order.models import Order 

# Register your models here.

@admin.register(Order)
class OrderAdmin(ModelAdmin):
    pass
