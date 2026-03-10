from rest_framework import serializers
from .models import Shipment

class ShipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Shipment
        fields = ['id', 'order_id', 'customer_id', 'shipping_method', 'status', 'shipping_address', 'shipping_cost', 'tracking_number', 'created_at']
