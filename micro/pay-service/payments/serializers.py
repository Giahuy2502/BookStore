from rest_framework import serializers
from .models import Payment

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = ['id', 'order_id', 'customer_id', 'payment_method', 'status', 'amount', 'transaction_id', 'created_at']
