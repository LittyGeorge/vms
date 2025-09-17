from django.db import models
from django.contrib.auth.models import AbstractUser
from vowner.models import *
from django.conf import settings


class Mechanic(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    experience_years = models.PositiveIntegerField()
    address = models.TextField()
    is_available = models.BooleanField(default=True)
   

    def __str__(self):
        return self.user.username


class MechanicMeeting(models.Model):
    mechanic = models.ForeignKey(Mechanic, on_delete=models.CASCADE)
    meeting_date = models.DateTimeField()
    location = models.CharField(max_length=255)
    note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Meeting with {self.mechanic.user.username} on {self.meeting_date.strftime('%Y-%m-%d %H:%M')}"
    


class MechanicAttendance(models.Model):
    mechanic = models.ForeignKey(Mechanic, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    check_in_time = models.TimeField(auto_now_add=True)
    note = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        unique_together = ('mechanic', 'date')  # Prevent multiple entries per day

    def __str__(self):
        return f"{self.mechanic.user.username} - {self.date}"
    
