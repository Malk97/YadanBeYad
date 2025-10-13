from django import forms
from .models import Organization
from tasks_app.models import Task  # 👈 Import Task model
from django.contrib.auth.models import User


class OrganizationSignupForm(forms.ModelForm):
    username = forms.CharField()
    email = forms.EmailField()
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Organization
        fields = ['org_name', 'description']


# 🧩 New form for posting/editing tasks
class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'location', 'duration_estimate', 'status']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
            'duration_estimate': forms.TextInput(attrs={'placeholder': 'e.g. 3 days'}),
        }
