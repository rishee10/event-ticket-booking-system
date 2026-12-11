
from rest_framework import serializers
from .models import Booking


class BookingCreateSerializer(serializers.Serializer):
    tickets = serializers.IntegerField(min_value=1)


# class BookingSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Booking
#         fields = [
#             "id",
#             "event",
#             "tickets",
#             "total_price",
#             "status",
#             "booked_at",
#         ]
#         read_only_fields = fields


class BookingSerializer(serializers.ModelSerializer):
    event_name = serializers.CharField(
        source="event.name",
        read_only=True
    )

    class Meta:
        model = Booking
        fields = [
            "id",
            "event",
            "event_name",
            "tickets",
            "total_price",
            "status",
            "booked_at",
        ]
        read_only_fields = fields

