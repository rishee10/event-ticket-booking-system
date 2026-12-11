
from django.urls import path

from .views import (
    EventListCreateView,
    EventSearchView,
    EventDetailView,
    AddSeatsView,
)

urlpatterns = [
    path("events", EventListCreateView.as_view(), name="event-list-create"),

    path("events/search", EventSearchView.as_view(), name="event-search"),

    path(
        "events/<int:pk>/add-seats",
        AddSeatsView.as_view(),
        name="add-event-seats"
    ),

    path("events/<int:pk>", EventDetailView.as_view(), name="event-detail"),
]
