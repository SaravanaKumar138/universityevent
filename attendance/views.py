from django.shortcuts import render, get_object_or_404
from .models import Attendance
from events.models import Registration

def mark_attendance(request, registration_id):
    registration = get_object_or_404(Registration, id=registration_id)
    Attendance.objects.get_or_create(registration=registration)
    return render(request, 'attendance/attendance_success.html', {'registration': registration})
