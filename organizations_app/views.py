# organizations_app/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import OrganizationSignupForm , TaskForm
from .models import Organization
from .models import Organization
from tasks_app.models import Task  # assuming you have a Task model

def signup_organization(request):
    if request.method == 'POST':
        form = OrganizationSignupForm(request.POST)
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('signup_organization')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup_organization')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        org = form.save(commit=False)
        org.user = user
        org.save()

        messages.success(request, "Organization account created successfully")
        return redirect('login', role='organization')

    form = OrganizationSignupForm()
    return render(request, 'accounts_app/signup_organization.html', {'form': form})


def dashboard(request):
    # Example: show all tasks posted by this organization
    organization = Organization.objects.get(user=request.user)
    tasks = Task.objects.filter(organization=organization)
    return render(request, 'organizations/dashboard.html', {'organization': organization, 'tasks': tasks})

def profile(request):
    organization = Organization.objects.get(user=request.user)
    return render(request, 'organizations/profile.html', {'organization': organization})

def edit_profile(request):
    organization = Organization.objects.get(user=request.user)

    if request.method == 'POST':
        org_name = request.POST.get('org_name')
        description = request.POST.get('description')
        contact_email = request.POST.get('contact_email')

        organization.org_name = org_name
        organization.description = description
        organization.contact_email = contact_email
        organization.save()

        return redirect('profile')

    return render(request, 'organizations/edit_profile.html', {'organization': organization})

def post_task(request):
    organization = Organization.objects.get(user=request.user)

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        location = request.POST.get('location')

        Task.objects.create(
            organization=organization,
            title=title,
            description=description,
            location=location
        )
        return redirect('dashboard')

    return render(request, 'organizations/post_task.html')


def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('dashboard')  # redirect after saving
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'organizations/edit_task.html', {'form': form, 'task': task})
