
from django.urls import path

from .views import (
    CreateBookingView,
    MyBookingsView,
    CancelBookingView,
)

urlpatterns = [
    path(
        "events/<int:event_id>/book",
        CreateBookingView.as_view(),
        name="create-booking"
    ),
    path(
        "bookings/me",
        MyBookingsView.as_view(),
        name="my-bookings"
    ),
    path(
        "bookings/<int:booking_id>/cancel",
        CancelBookingView.as_view(),
        name="cancel-booking"
    ),
]
