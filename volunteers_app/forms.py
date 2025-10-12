from django import forms
from .models import Volunteer

class VolunteerProfileForm(forms.ModelForm):
    class Meta:
        model = Volunteer
        fields = ['skills', 'availability']
        widgets = {
            'skills': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Add your skills...'}),
            'availability': forms.Textarea(attrs={'rows': 3, 'placeholder': 'When are you available?'}),
        }

class ApplicationForm(forms.Form):
    task_id = forms.IntegerField(widget=forms.HiddenInput)
