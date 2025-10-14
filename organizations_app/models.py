from django.db import models
from django.contrib.auth.models import User

#organizations_app
# Create your models here.

class Organization(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    org_name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    email = models.EmailField(max_length=254, unique=True)

    def __str__(self):
        return self.org_name

