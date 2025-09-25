from django.db import models
from events.models import Event

class EventAnalytics(models.Model):
    event = models.OneToOneField(Event, on_delete=models.CASCADE)
    total_registrations = models.IntegerField(default=0)
    total_attendance = models.IntegerField(default=0)
    feedback_score = models.FloatField(default=0.0)

    def __str__(self):
        return f'Analytics for {self.event.title}'
