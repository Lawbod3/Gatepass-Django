

from django.test import TestCase, Client
from rest_framework import status

from .models import User, House
from django.urls import reverse


class HouseTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(
            first_name='hawanat',
            last_name='olamide',
            email='hawa@email.com',
            password='hawanaTestUser',
            username='hawanat',
        )
        self.client = Client()

    def test_that_annoymouss_user_cannot_addhouse_returns403(self):
        self.client.login(username='hawanat', password='hawanaTestUser')
        url = reverse('add_house')
        data = {
            'house_number': 2,
            'address': "kano street",
            'user': self.user.id
        }
        response = self.client.post(url, data=data)
        self.assertEqual(response.status_code, 403)
