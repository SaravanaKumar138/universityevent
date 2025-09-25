from django.db import models
from events.models import Registration

class Attendance(models.Model):
    registration = models.ForeignKey(Registration, on_delete=models.CASCADE)
    attended_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.registration.student.username} - {self.registration.event.title}'
