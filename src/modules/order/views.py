from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from modules.order.models import Order
from modules.order.serializer import OrderSerializer

# Create your views here.

class OrderViewSet(ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer