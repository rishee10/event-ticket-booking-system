from django.shortcuts import render

# Create your views here.

from django.db import transaction
from django.db.models import F
from django.utils import timezone

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from events.models import Event
from .models import Booking
from .serializers import BookingSerializer, BookingCreateSerializer


class CreateBookingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, event_id):
        serializer = BookingCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        tickets = serializer.validated_data["tickets"]

        with transaction.atomic():
            updated = Event.objects.filter(
                pk=event_id,
                date_time__gt=timezone.now(),
                seats_available__gte=tickets
            ).update(
                seats_available=F("seats_available") - tickets
            )

            if updated == 0:
                if not Event.objects.filter(pk=event_id).exists():
                    return Response(
                        {"detail": "Event not found."},
                        status=status.HTTP_404_NOT_FOUND
                    )

                return Response(
                    {"detail": "Event is unavailable or has insufficient seats."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            event = Event.objects.get(pk=event_id)

            booking = Booking.objects.create(
                user=request.user,
                event=event,
                tickets=tickets,
                total_price=event.ticket_price * tickets
            )

        return Response(
            BookingSerializer(booking).data,
            status=status.HTTP_201_CREATED
        )


class MyBookingsView(ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(
            user=self.request.user
        ).select_related("event").order_by("-booked_at")


class CancelBookingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, booking_id):
        with transaction.atomic():
            booking = Booking.objects.select_related("event").filter(
                pk=booking_id
            ).first()

            if booking is None:
                return Response(
                    {"detail": "Booking not found."},
                    status=status.HTTP_404_NOT_FOUND
                )

            if booking.user_id != request.user.id:
                return Response(
                    {"detail": "You cannot cancel another user's booking."},
                    status=status.HTTP_403_FORBIDDEN
                )

            if booking.status == "cancelled":
                return Response(
                    {"detail": "Booking is already cancelled."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if booking.event.date_time <= timezone.now():
                return Response(
                    {"detail": "Cannot cancel a booking after the event starts."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            updated = Booking.objects.filter(
                pk=booking_id,
                user=request.user,
                status="confirmed"
            ).update(status="cancelled")

            if updated == 0:
                return Response(
                    {"detail": "Booking could not be cancelled."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            Event.objects.filter(pk=booking.event_id).update(
                seats_available=F("seats_available") + booking.tickets
            )

            booking.refresh_from_db()

        return Response(
            BookingSerializer(booking).data,
            status=status.HTTP_200_OK
        )
