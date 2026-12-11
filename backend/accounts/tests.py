from django.test import TestCase

from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase


class UserRegistrationTests(APITestCase):

    def setUp(self):
        self.register_url = "/api/auth/register"

        self.user_data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPass123!",
            "confirm_password": "TestPass123!"
        }

    def test_user_registration_success(self):
        response = self.client.post(
            self.register_url,
            self.user_data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(
            response.data["message"] == "User registered successfully"
        )

    def test_duplicate_username_registration(self):
        self.client.post(
            self.register_url,
            self.user_data,
            format="json"
        )

        response = self.client.post(
            self.register_url,
            self.user_data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_password_mismatch(self):
        invalid_data = self.user_data.copy()
        invalid_data["confirm_password"] = "DifferentPass123!"

        response = self.client.post(
            self.register_url,
            invalid_data,
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        
    def test_duplicate_email_registration(self):
        self.client.post(
            self.register_url,
            self.user_data,
            format="json"
        )

        second_user = self.user_data.copy()
        second_user["username"] = "anotheruser"

        response = self.client.post(
            self.register_url,
            second_user,
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class UserLoginTests(APITestCase):

    def setUp(self):
        self.login_url = "/api/auth/login"

        from django.contrib.auth.models import User

        User.objects.create_user(
            username="testuser",
            email="test@example.com",
            password="TestPass123!"
        )

    def test_login_success(self):
        response = self.client.post(
            self.login_url,
            {
                "username": "testuser",
                "password": "TestPass123!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_login_invalid_password(self):
        response = self.client.post(
            self.login_url,
            {
                "username": "testuser",
                "password": "WrongPassword123!"
            },
            format="json"
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

from rest_framework.test import APITestCase
from django.contrib.auth.models import User

class CurrentUserAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="normaluser",
            email="user@example.com",
            password="testpassword123"
        )

        self.admin = User.objects.create_user(
            username="adminuser",
            email="admin@example.com",
            password="testpassword123",
            is_staff=True
        )

    def test_authenticated_user_can_get_profile(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get("/api/auth/me")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["username"], "normaluser")
        self.assertFalse(response.data["is_staff"])

    def test_admin_can_get_profile(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.get("/api/auth/me")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["username"], "adminuser")
        self.assertTrue(response.data["is_staff"])

    def test_unauthenticated_user_cannot_get_profile(self):
        response = self.client.get("/api/auth/me")

        self.assertEqual(response.status_code, 401)