# alerts/permissions.py
from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Autorise uniquement le créateur d'une alerte à modifier ou supprimer.
    Les autres utilisateurs peuvent seulement lire.
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions sont autorisées pour toutes les requêtes GET, HEAD ou OPTIONS
        if request.method in permissions.SAFE_METHODS:
            return True

        # Écriture autorisée uniquement pour le créateur
        return obj.created_by == request.user
