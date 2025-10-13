from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password, ValidationError
from volunteers_app.models import Volunteer
from organizations_app.models import Organization
from .forms import OrganizationSignupForm, VolunteerSignupForm
from django import forms

# ---------- LOGIN ----------
def login_view(request, role):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            if role == 'volunteer':
                if hasattr(user, 'volunteer'):
                    login(request, user)
                    return redirect('volunteer_dashboard')
                else:
                    messages.error(request, "This account is not registered as a volunteer.")
            elif role == 'organization':
                if hasattr(user, 'organization'):
                    login(request, user)
                    return redirect('dashboard')
                else:
                    messages.error(request, "This account is not registered as an organization.")
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'accounts_app/login.html', {'role': role})

# ---------- LOGOUT ----------
def logout_view(request):
    logout(request)
    return redirect('home')

def signup_organization(request):
    if request.method == 'POST':
        form = OrganizationSignupForm(request.POST)
        if form.is_valid():
            org_name = form.cleaned_data['org_name']
            username = form.cleaned_data['username']
            email = form.cleaned_data.get('email', '')
            password = form.cleaned_data['password1']

            user = User.objects.create_user(username=username, email=email, password=password)

            messages.success(request, f"Organization account '{org_name}' created successfully.")
            return redirect('login', role='organization')
    else:
        form = OrganizationSignupForm()

    return render(request, 'accounts_app/signup_organization.html', {'form': form})

def signup_volunteer(request):
    if request.method == 'POST':
        form = VolunteerSignupForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data.get('email', '')
            password = form.cleaned_data['password1']
            skills = form.cleaned_data.get('skills', '')
            availability = form.cleaned_data.get('availability', '')

            user = User.objects.create_user(username=username, email=email, password=password)

            # إنشاء الـ Volunteer وربطه بالمستخدم
            Volunteer.objects.create(user=user, skills=skills, availability=availability)

            messages.success(request, f"Volunteer account '{username}' created successfully.")
            return redirect('login', role='volunteer')
    else:
        form = VolunteerSignupForm()

    return render(request, 'accounts_app/signup_volunteer.html', {'form': form})
