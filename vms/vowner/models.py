from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser
from django.apps import apps


def assign_mechanic():
    Mechanic = apps.get_model('mechanic', 'Mechanic')  
    mechanic = Mechanic.objects.first()
   

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=15, null=True, blank=True)

class Customer(models.Model):
    address = models.TextField()
    is_approved = models.BooleanField(default=False)
    vehicle_name = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=50)
    problem_description = models.TextField()
    vehicle_model = models.CharField(max_length=40)
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    def __str__(self):
        return self.user.username
    

class ServiceRequest(models.Model):
    username = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    vehicle_number = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='customer')
    description = models.TextField()
    requested_on = models.DateTimeField(default=timezone.now)
    completed_on  = models.DateTimeField(blank=True,null=True)
    mechanic_assigned = models.ForeignKey('mechanic.Mechanic', on_delete=models.SET_NULL, null=True, blank=True)
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Washing', 'Washing'),
        ('On Process', 'On Process'),   
        ('Completed', 'Completed'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')  

   
class Feedback(models.Model):
    username = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    service_request = models.ForeignKey(ServiceRequest, on_delete=models.CASCADE)
    rating = models.IntegerField()
    comments = models.TextField()
    submitted_on = models.DateTimeField(auto_now_add=True)


class History(models.Model):
    username = models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    service_request = models.ForeignKey(ServiceRequest, on_delete=models.CASCADE)
    vehicle_number = models.ForeignKey(Customer, on_delete=models.CASCADE)
    mechanic_assigned = models.ForeignKey('mechanic.Mechanic', on_delete=models.SET_NULL, null=True, blank=True)