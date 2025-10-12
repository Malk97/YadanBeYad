# volunteers_app/forms.py
from django import forms
from .models import Volunteer
from django.contrib.auth.models import User

class VolunteerSignupForm(forms.ModelForm):
    username = forms.CharField()
    email = forms.EmailField()
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Volunteer
        fields = ['skills', 'availability']

