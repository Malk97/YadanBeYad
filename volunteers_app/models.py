from django.db import models
from django.contrib.auth.models import User

#Volunteer
# Create your models here.

class Volunteer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    skills = models.TextField()
    availability = models.TextField()

    def __str__(self):
        return self.user.username