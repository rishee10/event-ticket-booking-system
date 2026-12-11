from django.test import TestCase

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from rest_framework import status
from rest_framework.test import APIClient

from events.models import Event


User = get_user_model()


class BookingAPITests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.user = User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="TestPassword123"
        )

        self.other_user = User.objects.create_user(
            username="otheruser",
            email="other@example.com",
            password="TestPassword123"
        )

        self.event = Event.objects.create(
            event_code="EVT001",
            name="Python Conference",
            venue="Indore Convention Centre",
            category="conference",
            date_time=timezone.now() + timedelta(days=10),
            ticket_price="500.00",
            seats_available=100
        )

        self.book_url = f"/api/events/{self.event.id}/book"
        self.my_bookings_url = "/api/bookings/me"

        self.client.force_authenticate(user=self.user)

    def test_user_can_book_tickets(self):
        response = self.client.post(
            self.book_url,
            {"tickets": 2},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )
        self.assertEqual(response.data["tickets"], 2)
        self.assertEqual(response.data["total_price"], "1000.00")

        self.event.refresh_from_db()
        self.assertEqual(self.event.seats_available, 98)

    def test_booking_fails_when_seats_are_insufficient(self):
        self.event.seats_available = 1
        self.event.save()

        response = self.client.post(
            self.book_url,
            {"tickets": 2},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.event.refresh_from_db()
        self.assertEqual(self.event.seats_available, 1)

    def test_booking_rejects_invalid_ticket_count(self):
        response = self.client.post(
            self.book_url,
            {"tickets": 0},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_unauthenticated_user_cannot_book(self):
        self.client.force_authenticate(user=None)

        response = self.client.post(
            self.book_url,
            {"tickets": 1},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_user_can_view_own_bookings(self):
        self.client.post(
            self.book_url,
            {"tickets": 2},
            format="json"
        )

        response = self.client.get(self.my_bookings_url)

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(len(response.data), 1)

    def test_user_can_cancel_booking(self):
        booking_response = self.client.post(
            self.book_url,
            {"tickets": 2},
            format="json"
        )

        booking_id = booking_response.data["id"]

        response = self.client.post(
            f"/api/bookings/{booking_id}/cancel"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )
        self.assertEqual(response.data["status"], "cancelled")

        self.event.refresh_from_db()
        self.assertEqual(self.event.seats_available, 100)

    def test_other_user_cannot_cancel_booking(self):
        booking_response = self.client.post(
            self.book_url,
            {"tickets": 2},
            format="json"
        )

        booking_id = booking_response.data["id"]

        self.client.force_authenticate(user=self.other_user)

        response = self.client.post(
            f"/api/bookings/{booking_id}/cancel"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )
