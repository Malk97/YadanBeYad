from django.contrib.auth.password_validation import validate_password
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from tasks_app.models import Task, TaskApplication
from django.core.validators import validate_email
from django.contrib.auth.models import User
from .forms import VolunteerSignupForm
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
        volunteer.save()

        messages.success(request, "Volunteer account created successfully")
        return redirect('login', role='volunteer')

    form = VolunteerSignupForm()
    return render(request, 'accounts_app/signup_volunteer.html', {'form': form})

@login_required
def profile_view(request):
    volunteer, _ = Volunteer.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = VolunteerSignupForm(request.POST, instance=volunteer)
        if form.is_valid():
            form.save()
            return redirect('volunteer_profile')
    else:
        form = VolunteerSignupForm(instance=volunteer)
    return render(request, 'volunteers_app/edit_profile.html', {'form': form})

@login_required
def dashboard_view(request):
    tasks = Task.objects.all()
    return render(request, 'volunteers_app/volunteer_dashboard.html', {'tasks': tasks})

@login_required
def apply_task(request, task_id):
    volunteer = get_object_or_404(Volunteer, user=request.user)
    task = get_object_or_404(Task, id=task_id)
    if request.method == 'POST':
        TaskApplication.objects.create(task=task, volunteer=volunteer, status='Pending')
        return redirect('volunteer_dashboard')
    return render(request, 'volunteers_app/apply_task.html', {'task': task})

def volunteer_dashboard(request):
    volunteer = get_object_or_404(Volunteer, user=request.user)
    tasks = Task.objects.filter(status='open')
    applications = TaskApplication.objects.filter(volunteer=volunteer)
    return render(request, 'volunteers/dashboard.html', {
        'volunteer': volunteer,
        'tasks': tasks,
        'applications': applications
    })

def apply_for_task(request, task_id):
    volunteer = get_object_or_404(Volunteer, user=request.user)
    task = get_object_or_404(Task, id=task_id)
    from tasks_app.models import TaskApplication
    application, created = TaskApplication.objects.get_or_create(
        volunteer=volunteer,
        task=task,
        defaults={'status': 'Pending'}
    )
    if not created:
        messages.warning(request, "You have already applied for this task.")
    else:
        messages.success(request, f"You have applied for '{task.title}' successfully!")
    return redirect('volunteer_dashboard')