from rest_framework import serializers
from .models import RecommendationLog

class RecommendationLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecommendationLog
        fields = ['id', 'customer_id', 'source', 'created_at']
