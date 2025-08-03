from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import BasePermission

from modules.order.models import Order
from modules.order.serializer import OrderSerializer
from modules.skill.permission import IsAdminOrReadOnly




# Create your views here.

class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    # permission_classes = [IsAdminOrReadOnly,]
    permission_classes = [BasePermission,]
