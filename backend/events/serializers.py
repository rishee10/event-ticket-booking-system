
from django.utils import timezone
from rest_framework import serializers

from .models import Event


class EventSerializer(serializers.ModelSerializer):

    class Meta:
        model = Event
        fields = [
            "id",
            "event_code",
            "name",
            "venue",
            "category",
            "date_time",
            "ticket_price",
            "seats_available",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate_event_code(self, value):
        value = value.strip()

        queryset = Event.objects.filter(event_code=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "An event with this event code already exists."
            )

        return value

    def validate_date_time(self, value):
        if value <= timezone.now():
            raise serializers.ValidationError(
                "Event date and time must be in the future."
            )

        return value

    def validate_ticket_price(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Ticket price cannot be negative."
            )

        return value

    def validate_seats_available(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Available seats cannot be negative."
            )

        return value



# from rest_framework import serializers


class AddSeatsSerializer(serializers.Serializer):
    seats = serializers.IntegerField(min_value=1)
