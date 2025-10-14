from django.db import models
from django.contrib.auth.models import User

#Volunteer
# Create your models here.

class Volunteer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    skills = models.TextField(blank=True)
    availability = models.CharField(max_length=255, blank=True)
    email = models.EmailField(max_length=254, unique=True)


    def __str__(self):
        return self.user.username