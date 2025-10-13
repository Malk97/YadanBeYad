from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password, ValidationError
from volunteers_app.models import Volunteer
from organizations_app.models import Organization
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


# ---------- FORMS ----------
class OrganizationSignupForm(forms.Form):
    org_name = forms.CharField()
    username = forms.CharField()
    email = forms.EmailField(required=False)
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)

class VolunteerSignupForm(forms.Form):
    username = forms.CharField()
    email = forms.EmailField(required=False)
    password1 = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(widget=forms.PasswordInput)
    skills = forms.CharField(widget=forms.Textarea, required=False)
    availability = forms.CharField(required=False)


# ---------- ORGANIZATION SIGNUP ----------
def signup_organization(request):
    if request.method == 'POST':
        form = OrganizationSignupForm(request.POST)
        if form.is_valid():
            org_name = form.cleaned_data['org_name']
            username = form.cleaned_data['username']
            email = form.cleaned_data.get('email', '')
            p1 = form.cleaned_data['password1']
            p2 = form.cleaned_data['password2']

            # ---- Validations ----
            if User.objects.filter(username=username).exists():
                form.add_error('username', "Username already exists.")
            if p1 != p2:
                form.add_error('password2', "Passwords do not match.")
            try:
                validate_password(p1)
            except ValidationError as e:
                form.add_error('password1', e)

            # ---- Create user & organization ----
            if not form.errors:
                user = User.objects.create_user(username=username, email=email, password=p1)
                Organization.objects.create(user=user, org_name=org_name)
                messages.success(request, f"Organization '{org_name}' created successfully!")
                return redirect('login', role='organization')
    else:
        form = OrganizationSignupForm()

    return render(request, 'accounts_app/signup_organization.html', {'form': form})


# ---------- VOLUNTEER SIGNUP ----------
def signup_volunteer(request):
    if request.method == 'POST':
        form = VolunteerSignupForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data.get('email', '')
            p1 = form.cleaned_data['password1']
            p2 = form.cleaned_data['password2']
            skills = form.cleaned_data.get('skills', '')
            availability = form.cleaned_data.get('availability', '')

            # ---- Validations ----
            if User.objects.filter(username=username).exists():
                form.add_error('username', "Username already exists.")
            if p1 != p2:
                form.add_error('password2', "Passwords do not match.")
            try:
                validate_password(p1)
            except ValidationError as e:
                form.add_error('password1', e)

            # ---- Create user & volunteer ----
            if not form.errors:
                user = User.objects.create_user(username=username, email=email, password=p1)
                Volunteer.objects.create(user=user, skills=skills, availability=availability)
                messages.success(request, f"Volunteer '{username}' created successfully!")
                return redirect('login', role='volunteer')
    else:
        form = VolunteerSignupForm()

    return render(request, 'accounts_app/signup_volunteer.html', {'form': form})
