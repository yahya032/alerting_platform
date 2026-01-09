# alerts/tests.py
from django.test import TestCase
from rest_framework.test import APIClient
from accounts.models import User
from .models import Alert

class AlertAPITest(TestCase):
    def setUp(self):
        # Crée un superutilisateur
        self.user = User.objects.create_superuser(
            username='testuser',
            email='testuser@supnum.mr',
            password='strongpassword123'
        )
        # Crée le client API et authentifie l'utilisateur
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_create_alert(self):
        data = {
            'title': 'Alerte de test',
            'message': 'Ceci est une alerte pour test'
        }
        # Format json obligatoire
        response = self.client.post('/api/alerts/', data, format='json')
        self.assertEqual(response.status_code, 201)  # Doit réussir
        self.assertEqual(Alert.objects.count(), 1)
        self.assertEqual(Alert.objects.first().title, 'Alerte de test')
        self.assertEqual(Alert.objects.first().created_by, self.user)  # Vérifie l'auteur

    def test_get_alerts(self):
        # Crée deux alertes
        Alert.objects.create(title='Alerte 1', message='Message 1', created_by=self.user)
        Alert.objects.create(title='Alerte 2', message='Message 2', created_by=self.user)
        
        response = self.client.get('/api/alerts/', format='json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)  # Vérifie qu'il y a bien deux alertes
        titles = [alert['title'] for alert in response.data]
        self.assertIn('Alerte 1', titles)
        self.assertIn('Alerte 2', titles)
