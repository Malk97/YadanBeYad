from django.db import models
from organizations_app.models import Organization
from volunteers_app.models import Volunteer
#task_app
# Create your models here.

class Task(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    required_skills = models.TextField()
    duration_estimate = models.IntegerField()
    is_remote = models.BooleanField(default=False)
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    location = models.CharField(max_length=255, blank=True, null=True)
    duration_estimate = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=[('open', 'Open'), ('in_progress', 'In Progress'), ('completed', 'Completed')],
        default='open'
    )

    def __str__(self):
        return self.title

class TaskApplication(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Accepted', 'Accepted'),
        ('Rejected', 'Rejected'),
    ]
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='applications')
    volunteer = models.ForeignKey(Volunteer, on_delete=models.CASCADE, default='Pending')
    status = models.CharField(max_length=50)
    applied_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"{self.volunteer.user.username} -> {self.task.title}"
