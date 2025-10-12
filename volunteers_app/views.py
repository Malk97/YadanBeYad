from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import VolunteerProfileForm, ApplicationForm
from .models import Volunteer
from tasks_app.models import Task, TaskApplication
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import VolunteerProfileForm

def signup_volunteer(request):
    if request.method == 'POST':
        form = VolunteerProfileForm(request.POST)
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

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        volunteer = form.save(commit=False)
        volunteer.user = user
        volunteer.save()

        messages.success(request, "Volunteer account created successfully")
        return redirect('login_volunteer')

    form = VolunteerProfileForm()
    return render(request, 'accounts_app/signup_volunteer.html', {'form': form})

@login_required
def profile_view(request):
    volunteer, _ = Volunteer.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = VolunteerProfileForm(request.POST, instance=volunteer)
        if form.is_valid():
            form.save()
            return redirect('volunteer_profile')
    else:
        form = VolunteerProfileForm(instance=volunteer)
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
