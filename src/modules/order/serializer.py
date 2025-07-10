from rest_framework import serializers

from modules.order.models import Order

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        managed = True
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'
        fields = '__all__'

    