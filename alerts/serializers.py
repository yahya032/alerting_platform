# alerts/serializers.py
from rest_framework import serializers
from .models import Alert, Notification

class AlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = Alert
        fields = ['id', 'title', 'message', 'created_by', 'created_at', 'is_active']
        read_only_fields = ['created_by', 'created_at']  # <-- important

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'alert', 'recipient', 'read', 'sent_at']
