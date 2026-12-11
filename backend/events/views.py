
from django.utils import timezone
from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Event
from .serializers import EventSerializer
from .permissions import IsAdminUserOrReadOnly


class EventListCreateView(generics.ListCreateAPIView):

    serializer_class = EventSerializer
    permission_classes = [IsAdminUserOrReadOnly]

    def get_queryset(self):
        return Event.objects.filter(
            date_time__gt=timezone.now()
        ).order_by("date_time")


class EventSearchView(generics.ListAPIView):

    serializer_class = EventSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        queryset = Event.objects.filter(
            date_time__gt=timezone.now()
        )

        params = self.request.query_params

        name = params.get("name")
        venue = params.get("venue")
        category = params.get("category")

        start_date = params.get("start_date")
        end_date = params.get("end_date")

        min_price = params.get("min_price")
        max_price = params.get("max_price")

        if name:
            queryset = queryset.filter(name__icontains=name)

        if venue:
            queryset = queryset.filter(venue__icontains=venue)

        if category:
            queryset = queryset.filter(category__iexact=category)

        if start_date:
            queryset = queryset.filter(date_time__date__gte=start_date)

        if end_date:
            queryset = queryset.filter(date_time__date__lte=end_date)

        if min_price:
            queryset = queryset.filter(ticket_price__gte=min_price)

        if max_price:
            queryset = queryset.filter(ticket_price__lte=max_price)

        return queryset.order_by("date_time")


class EventDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsAdminUserOrReadOnly]
