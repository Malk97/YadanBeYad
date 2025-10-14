from django.contrib.auth.password_validation import validate_password
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from tasks_app.models import Task, TaskApplication
from django.core.validators import validate_email
from django.contrib.auth.models import User
from .forms import VolunteerSignupForm
from django.contrib.auth import logout
from django.contrib import messages
from .models import Volunteer


def signup_volunteer(request):
    if request.method == 'POST':
        form = VolunteerSignupForm(request.POST)
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('signup_volunteer')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup_volunteer')

        if len(password1)<8:
            messages.error(request,"password less than 8")
            return redirect('signup_volunteer')
        try:
            validate_password(password1)
        except ValidationError as e:
            for error in e.messages:
                messages.error(request, error)
            return redirect('signup_volunteer')
        
        if not email:
            messages.error(request, "Please, Enter your email")
            return redirect('signup_volunteer')
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Email is not valid")
            return redirect('signup_volunteer')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "This email already exists.")
            return redirect('signup_volunteer')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        volunteer = form.save(commit=False)
        volunteer.user = user
        volunteer.email = email  
        volunteer.save()


        messages.success(request, "Volunteer account created successfully")
        return redirect('login', role='volunteer')

    form = VolunteerSignupForm()
    return render(request, 'accounts_app/signup_volunteer.html', {'form': form})

@login_required
def volunteer_profile(request):
    volunteer = get_object_or_404(Volunteer, user=request.user)
    return render(request, "volunteers/volunteer_profile.html", {"volunteer": volunteer})

@login_required
def volunteer_edit_profile(request):
    volunteer = get_object_or_404(Volunteer, user=request.user)

    if request.method == "POST":
        skills = request.POST.get("skills", "")
        availability = request.POST.get("availability", "")

        volunteer.skills = skills
        volunteer.availability = availability
        volunteer.save()

        messages.success(request, "Your profile has been updated successfully.")
        return redirect("volunteer_profile")

    return render(request, "volunteers/volunteer_edit_profile.html", {"volunteer": volunteer})



