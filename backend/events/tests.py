# from django.test import TestCase

# # Create your tests here.

# from datetime import timedelta

# from django.contrib.auth.models import User
# from django.utils import timezone
# from rest_framework import status
# from rest_framework.test import APITestCase
# from datetime import timedelta
# from django.utils import timezone


# class EventAPITests(APITestCase):

#     def setUp(self):
#         self.admin_user = User.objects.create_user(
#             username="admin",
#             email="admin@example.com",
#             password="AdminPass123!",
#             is_staff=True
#         )

#         self.normal_user = User.objects.create_user(
#             username="normal",
#             email="normal@example.com",
#             password="UserPass123!"
#         )

#         self.events_url = "/api/events"

#         self.event_data = {
#             "event_code": "EVT001",
#             "name": "Python Developer Conference",
#             "venue": "Indore Convention Centre",
#             "category": "conference",
#             "date_time": (
#                 timezone.now() + timedelta(days=10)
#             ).isoformat(),
#             "ticket_price": "499.00",
#             "seats_available": 100
#         }

#     def test_admin_can_create_event(self):
#         self.client.force_authenticate(user=self.admin_user)

#         response = self.client.post(
#             self.events_url,
#             self.event_data,
#             format="json"
#         )

#         self.assertEqual(
#             response.status_code,
#             status.HTTP_201_CREATED
#         )

#         self.assertEqual(
#             response.data["event_code"],
#             "EVT001"
#         )

#     def test_normal_user_cannot_create_event(self):
#         self.client.force_authenticate(user=self.normal_user)

#         response = self.client.post(
#             self.events_url,
#             self.event_data,
#             format="json"
#         )

#         self.assertEqual(
#             response.status_code,
#             status.HTTP_403_FORBIDDEN
#         )

#     def test_unauthenticated_user_cannot_create_event(self):
#         response = self.client.post(
#             self.events_url,
#             self.event_data,
#             format="json"
#         )

#         self.assertEqual(
#             response.status_code,
#             status.HTTP_401_UNAUTHORIZED
#         )

#     def test_duplicate_event_code_rejected(self):
#         self.client.force_authenticate(user=self.admin_user)

#         self.client.post(
#             self.events_url,
#             self.event_data,
#             format="json"
#         )

#         response = self.client.post(
#             self.events_url,
#             self.event_data,
#             format="json"
#         )

#         self.assertEqual(
#             response.status_code,
#             status.HTTP_400_BAD_REQUEST
#         )

#     def test_past_event_creation_rejected(self):
#         self.client.force_authenticate(user=self.admin_user)

#         invalid_data = self.event_data.copy()
#         invalid_data["date_time"] = (
#             timezone.now() - timedelta(days=2)
#         ).isoformat()

#         response = self.client.post(
#             self.events_url,
#             invalid_data,
#             format="json"
#         )

#         self.assertEqual(
#             response.status_code,
#             status.HTTP_400_BAD_REQUEST
#         )

#     def test_negative_ticket_price_rejected(self):
#         self.client.force_authenticate(user=self.admin_user)

#         invalid_data = self.event_data.copy()
#         invalid_data["ticket_price"] = "-100.00"

#         response = self.client.post(
#             self.events_url,
#             invalid_data,
#             format="json"
#         )

#         self.assertEqual(
#             response.status_code,
#             status.HTTP_400_BAD_REQUEST
#         )

    
# from datetime import timedelta
# from django.utils import timezone


# def create_test_event(self, event_code="EVT001", name="Python Conference",
#                       venue="Indore Convention Centre",
#                       category="conference", days=10,
#                       price="499.00", seats=100):

#     return {
#         "event_code": event_code,
#         "name": name,
#         "venue": venue,
#         "category": category,
#         "date_time": (
#             timezone.now() + timedelta(days=days)
#         ).isoformat(),
#         "ticket_price": price,
#         "seats_available": seats
#     }


# def test_search_events_by_name(self):
#     self.client.force_authenticate(user=self.admin_user)

#     event = self.create_test_event()
#     self.client.post(self.events_url, event, format="json")

#     response = self.client.get(
#         "/api/events/search",
#         {"name": "Python"}
#     )

#     self.assertEqual(response.status_code, status.HTTP_200_OK)
#     self.assertEqual(len(response.data), 1)


# def test_search_events_by_venue(self):
#     self.client.force_authenticate(user=self.admin_user)

#     event = self.create_test_event()
#     self.client.post(self.events_url, event, format="json")

#     response = self.client.get(
#         "/api/events/search",
#         {"venue": "Indore"}
#     )

#     self.assertEqual(response.status_code, status.HTTP_200_OK)
#     self.assertEqual(len(response.data), 1)


# def test_search_events_by_category(self):
#     self.client.force_authenticate(user=self.admin_user)

#     event = self.create_test_event()
#     self.client.post(self.events_url, event, format="json")

#     response = self.client.get(
#         "/api/events/search",
#         {"category": "conference"}
#     )

#     self.assertEqual(response.status_code, status.HTTP_200_OK)
#     self.assertEqual(len(response.data), 1)


# def test_filter_events_by_price_range(self):
#     self.client.force_authenticate(user=self.admin_user)

#     cheap_event = self.create_test_event(
#         event_code="EVT001", price="200.00"
#     )

#     expensive_event = self.create_test_event(
#         event_code="EVT002", name="Tech Expo",
#         price="1000.00"
#     )

#     self.client.post(self.events_url, cheap_event, format="json")
#     self.client.post(self.events_url, expensive_event, format="json")

#     response = self.client.get(
#         "/api/events/search",
#         {"min_price": "100", "max_price": "500"}
#     )

#     self.assertEqual(response.status_code, status.HTTP_200_OK)
#     self.assertEqual(len(response.data), 1)
#     self.assertEqual(response.data[0]["event_code"], "EVT001")


# def test_filter_events_by_date_range(self):
#     self.client.force_authenticate(user=self.admin_user)

#     event = self.create_test_event(days=10)
#     self.client.post(self.events_url, event, format="json")

#     today = timezone.localdate()
#     start_date = today + timedelta(days=5)
#     end_date = today + timedelta(days=15)

#     response = self.client.get(
#         "/api/events/search",
#         {
#             "start_date": start_date.isoformat(),
#             "end_date": end_date.isoformat()
#         }
#     )

#     self.assertEqual(response.status_code, status.HTTP_200_OK)
#     self.assertEqual(len(response.data), 1)


# def test_admin_can_update_event(self):
#     self.client.force_authenticate(user=self.admin_user)

#     event = self.client.post(
#         self.events_url,
#         self.create_test_event(),
#         format="json"
#     )

#     event_id = event.data["id"]

#     updated_data = self.create_test_event(
#         event_code="EVT001",
#         name="Updated Python Conference"
#     )

#     response = self.client.put(
#         f"/api/events/{event_id}",
#         updated_data,
#         format="json"
#     )

#     self.assertEqual(response.status_code, status.HTTP_200_OK)
#     self.assertEqual(
#         response.data["name"],
#         "Updated Python Conference"
#     )


# def test_normal_user_cannot_update_event(self):
#     self.client.force_authenticate(user=self.admin_user)

#     event = self.client.post(
#         self.events_url,
#         self.create_test_event(),
#         format="json"
#     )

#     self.client.force_authenticate(user=self.normal_user)

#     response = self.client.put(
#         f"/api/events/{event.data['id']}",
#         self.create_test_event(),
#         format="json"
#     )

#     self.assertEqual(
#         response.status_code,
#         status.HTTP_403_FORBIDDEN
#     )


# def test_admin_can_delete_event(self):
#     self.client.force_authenticate(user=self.admin_user)

#     event = self.client.post(
#         self.events_url,
#         self.create_test_event(),
#         format="json"
#     )

#     response = self.client.delete(
#         f"/api/events/{event.data['id']}"
#     )

#     self.assertEqual(
#         response.status_code,
#         status.HTTP_204_NO_CONTENT
#     )


# def test_normal_user_cannot_delete_event(self):
#     self.client.force_authenticate(user=self.admin_user)

#     event = self.client.post(
#         self.events_url,
#         self.create_test_event(),
#         format="json"
#     )

#     self.client.force_authenticate(user=self.normal_user)

#     response = self.client.delete(
#         f"/api/events/{event.data['id']}"
#     )

#     self.assertEqual(
#         response.status_code,
#         status.HTTP_403_FORBIDDEN
#     )



from datetime import timedelta

from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase


class EventAPITests(APITestCase):

    def setUp(self):
        # Create admin user
        self.admin_user = User.objects.create_user(
            username="admin",
            email="admin@example.com",
            password="AdminPass123!",
            is_staff=True
        )

        # Create normal user
        self.normal_user = User.objects.create_user(
            username="normal",
            email="normal@example.com",
            password="UserPass123!"
        )

        self.events_url = "/api/events"

    # --------------------------------------------------
    # Helper Method
    # --------------------------------------------------

    def create_test_event(
        self,
        event_code="EVT001",
        name="Python Conference",
        venue="Indore Convention Centre",
        category="conference",
        days=10,
        price="499.00",
        seats=100
    ):
        return {
            "event_code": event_code,
            "name": name,
            "venue": venue,
            "category": category,
            "date_time": (
                timezone.now() + timedelta(days=days)
            ).isoformat(),
            "ticket_price": price,
            "seats_available": seats
        }

    # --------------------------------------------------
    # Event Creation Tests
    # --------------------------------------------------

    def test_admin_can_create_event(self):
        self.client.force_authenticate(user=self.admin_user)

        response = self.client.post(
            self.events_url,
            self.create_test_event(),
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
            self.create_test_event(),
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

    def test_unauthenticated_user_cannot_create_event(self):
        response = self.client.post(
            self.events_url,
            self.create_test_event(),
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
            self.create_test_event(),
            format="json"
        )

        response = self.client.post(
            self.events_url,
            self.create_test_event(),
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_past_event_creation_rejected(self):
        self.client.force_authenticate(user=self.admin_user)

        invalid_data = self.create_test_event(days=-2)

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

        invalid_data = self.create_test_event(
            price="-100.00"
        )

        response = self.client.post(
            self.events_url,
            invalid_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # --------------------------------------------------
    # Event Search Tests
    # --------------------------------------------------

    def test_search_events_by_name(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.create_test_event()

        self.client.post(
            self.events_url,
            event,
            format="json"
        )

        response = self.client.get(
            "/api/events/search",
            {"name": "Python"}
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

    def test_search_events_by_venue(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.create_test_event()

        self.client.post(
            self.events_url,
            event,
            format="json"
        )

        response = self.client.get(
            "/api/events/search",
            {"venue": "Indore"}
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

    def test_search_events_by_category(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.create_test_event()

        self.client.post(
            self.events_url,
            event,
            format="json"
        )

        response = self.client.get(
            "/api/events/search",
            {"category": "conference"}
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

    # --------------------------------------------------
    # Event Filtering Tests
    # --------------------------------------------------

    def test_filter_events_by_price_range(self):
        self.client.force_authenticate(user=self.admin_user)

        cheap_event = self.create_test_event(
            event_code="EVT001",
            price="200.00"
        )

        expensive_event = self.create_test_event(
            event_code="EVT002",
            name="Tech Expo",
            price="1000.00"
        )

        self.client.post(
            self.events_url,
            cheap_event,
            format="json"
        )

        self.client.post(
            self.events_url,
            expensive_event,
            format="json"
        )

        response = self.client.get(
            "/api/events/search",
            {
                "min_price": "100",
                "max_price": "500"
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

        self.assertEqual(
            response.data[0]["event_code"],
            "EVT001"
        )

    def test_filter_events_by_date_range(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.create_test_event(days=10)

        self.client.post(
            self.events_url,
            event,
            format="json"
        )

        today = timezone.localdate()

        start_date = today + timedelta(days=5)
        end_date = today + timedelta(days=15)

        response = self.client.get(
            "/api/events/search",
            {
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat()
            }
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

    # --------------------------------------------------
    # Event Update Tests
    # --------------------------------------------------

    def test_admin_can_update_event(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.client.post(
            self.events_url,
            self.create_test_event(),
            format="json"
        )

        event_id = event.data["id"]

        updated_data = self.create_test_event(
            event_code="EVT001",
            name="Updated Python Conference"
        )

        response = self.client.put(
            f"{self.events_url}/{event_id}",
            updated_data,
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data["name"],
            "Updated Python Conference"
        )

    def test_normal_user_cannot_update_event(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.client.post(
            self.events_url,
            self.create_test_event(),
            format="json"
        )

        self.client.force_authenticate(user=self.normal_user)

        response = self.client.put(
            f"{self.events_url}/{event.data['id']}",
            self.create_test_event(),
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

    # --------------------------------------------------
    # Event Delete Tests
    # --------------------------------------------------

    def test_admin_can_delete_event(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.client.post(
            self.events_url,
            self.create_test_event(),
            format="json"
        )

        response = self.client.delete(
            f"{self.events_url}/{event.data['id']}"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

    def test_normal_user_cannot_delete_event(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.client.post(
            self.events_url,
            self.create_test_event(),
            format="json"
        )

        self.client.force_authenticate(user=self.normal_user)

        response = self.client.delete(
            f"{self.events_url}/{event.data['id']}"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )
        
    def test_admin_can_add_seats(self):
        self.client.force_authenticate(user=self.admin_user)
        
        event = self.client.post(
            self.events_url,
            self.create_test_event(seats=50),
            format="json"
        )

        response = self.client.post(
            f"/api/events/{event.data['id']}/add-seats",
            {"seats": 20},
            format="json"
            )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.assertEqual(response.data["seats_available"], 70)


    def test_normal_user_cannot_add_seats(self):
        
        self.client.force_authenticate(user=self.admin_user)
        
        event = self.client.post(
            self.events_url,
            self.create_test_event(seats=50),
            format="json"
            
            )

        self.client.force_authenticate(user=self.normal_user)

        response = self.client.post(
            
            f"/api/events/{event.data['id']}/add-seats",
            {"seats": 20},
            format="json"
            )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )


    def test_add_seats_rejects_zero_or_negative_value(self):
        
        self.client.force_authenticate(user=self.admin_user)
        
        event = self.client.post(
            self.events_url,
            self.create_test_event(seats=50),
            format="json"
        )

        for seats in [0, -5]:
            
            response = self.client.post(
                f"/api/events/{event.data['id']}/add-seats",
                {"seats": seats},
                format="json"
                
            )

            self.assertEqual(
                response.status_code,
                status.HTTP_400_BAD_REQUEST
            )


    def test_unauthenticated_user_cannot_add_seats(self):
        self.client.force_authenticate(user=self.admin_user)

        event = self.client.post(
            self.events_url,
            self.create_test_event(seats=50),
            format="json"
            
        )

        self.client.force_authenticate(user=None)

        response = self.client.post(
            
            f"/api/events/{event.data['id']}/add-seats",
            {"seats": 20},
            format="json"
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
            
        )

