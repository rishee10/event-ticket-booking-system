from django.shortcuts import render

# Create your views here.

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
