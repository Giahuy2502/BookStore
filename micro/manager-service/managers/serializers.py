from rest_framework import serializers
from .models import ManagerNote

class ManagerNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ManagerNote
        fields = ['id', 'title', 'note', 'created_at']
