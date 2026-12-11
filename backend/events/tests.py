from django.test import TestCase

# Create your tests here.

from datetime import timedelta

from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase


class EventAPITests(APITestCase):

    def setUp(self):
        self.admin_user = User.objects.create_user(
            username="admin",
            email="admin@example.com",
            password="AdminPass123!",
            is_staff=True
        )

        self.normal_user = User.objects.create_user(
            username="normal",
            email="normal@example.com",
            password="UserPass123!"
        )

        self.events_url = "/api/events"

        self.event_data = {
            "event_code": "EVT001",
            "name": "Python Developer Conference",
            "venue": "Indore Convention Centre",
            "category": "conference",
            "date_time": (
                timezone.now() + timedelta(days=10)
            ).isoformat(),
            "ticket_price": "499.00",
            "seats_available": 100
        }

    def test_admin_can_create_event(self):
        self.client.force_authenticate(user=self.admin_user)

        response = self.client.post(
            self.events_url,
            self.event_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            response.data["event_code"],
            "EVT001"
        )

    def test_normal_user_cannot_create_event(self):
        self.client.force_authenticate(user=self.normal_user)

        response = self.client.post(
            self.events_url,
            self.event_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

    def test_unauthenticated_user_cannot_create_event(self):
        response = self.client.post(
            self.events_url,
            self.event_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_duplicate_event_code_rejected(self):
        self.client.force_authenticate(user=self.admin_user)

        self.client.post(
            self.events_url,
            self.event_data,
            format="json"
        )

        response = self.client.post(
            self.events_url,
            self.event_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_past_event_creation_rejected(self):
        self.client.force_authenticate(user=self.admin_user)

        invalid_data = self.event_data.copy()
        invalid_data["date_time"] = (
            timezone.now() - timedelta(days=2)
        ).isoformat()

        response = self.client.post(
            self.events_url,
            invalid_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_negative_ticket_price_rejected(self):
        self.client.force_authenticate(user=self.admin_user)

        invalid_data = self.event_data.copy()
        invalid_data["ticket_price"] = "-100.00"

        response = self.client.post(
            self.events_url,
            invalid_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )
