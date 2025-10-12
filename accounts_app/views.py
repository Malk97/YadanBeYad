# accounts_app/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from volunteers_app.models import Volunteer
from organizations_app.models import Organization

def login_view(request, role):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            if role == 'volunteer':
                try:
                    user.volunteer
                    login(request, user)
                    return redirect('volunteer_dashboard')
                except Volunteer.DoesNotExist:
                    messages.error(request, "This user is not a volunteer")
            elif role == 'organization':
                try:
                    user.organization
                    login(request, user)
                    return redirect('organization_dashboard')
                except Organization.DoesNotExist:
                    messages.error(request, "This user is not an organization")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'accounts_app/login.html', {'role': role})

def logout_view(request):
    logout(request)
    return redirect('home')
