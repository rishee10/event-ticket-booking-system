from django.db import models

# Create your models here.

from django.utils import timezone


class Event(models.Model):

    CATEGORY_CHOICES = [
        ("concert", "Concert"),
        ("conference", "Conference"),
        ("sports", "Sports"),
        ("theatre", "Theatre"),
        ("other", "Other"),
    ]

    event_code = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(max_length=200)

    venue = models.CharField(max_length=200)

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    date_time = models.DateTimeField()

    ticket_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    seats_available = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["date_time"]

    def __str__(self):
        return f"{self.name} ({self.event_code})"

    @property
    def is_upcoming(self):
        return self.date_time > timezone.now()
