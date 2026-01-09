# alerts/views.py
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Alert, Notification
from .serializers import AlertSerializer, NotificationSerializer
from .permissions import IsOwnerOrReadOnly

class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    # ✅ perform_create doit être à l'intérieur de la classe
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]
