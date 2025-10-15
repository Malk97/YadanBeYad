# organizations_app/views.py
from django.contrib.auth.password_validation import validate_password
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import OrganizationSignupForm , TaskForm
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.contrib.auth.models import User
from django.contrib.auth import logout
from django.contrib import messages
from tasks_app.models import Task , TaskApplication 
from .models import Organization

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
        
        if len(password1)<8:
            messages.error(request,"password less than 8")
            return redirect('signup_organization')
        try:
            validate_password(password1)
        except ValidationError as e:
            for error in e.messages:
                messages.error(request, error)
            return redirect('signup_organization')
        
        if not email:
            messages.error(request, "Please, Enter your email")
            return redirect('signup_organization')
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Email is not valid")
            return redirect('signup_organization')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "This email already exists.")
            return redirect('signup_organization')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        org = form.save(commit=False)
        org.user = user
        org.email = email  
        org.save()

        messages.success(request, "Organization account created successfully")
        return redirect('login', role='organization')

    form = OrganizationSignupForm()
    return render(request, 'accounts_app/signup_organization.html', {'form': form})

def dashboard(request):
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
        email = request.POST.get('email')

        organization.org_name = org_name
        organization.description = description
        organization.email = email
        organization.save()

        return redirect('profile')

    return render(request, 'organizations/edit_profile.html', {'organization': organization})

def post_task(request):
    organization = Organization.objects.get(user=request.user)

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        location = request.POST.get('location')
        duration_estimate=request.POST.get('duration_estimate')
        status=request.POST.get('status')

        Task.objects.create(
            organization=organization,
            title=title,
            description=description,
            location=location,
            duration_estimate=duration_estimate,
            status=status
        )
        return redirect('dashboard')

    return render(request, 'organizations/post_task.html')

def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('dashboard') 
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'organizations/edit_task.html', {'form': form, 'task': task})

def logout_view(request):
    logout(request)
    return redirect('home')


@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, organization__user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, f'Task "{task.title}" deleted successfully.')
        return redirect('dashboard')

    return render(request, 'organizations/delete_task.html', {'task': task})

@login_required
def delete_account(request):
    organization = request.user.organization  # Assuming OneToOneField to User

    if request.method == 'POST':
        # Delete the organization and associated user
        user = request.user
        organization.delete()
        user.delete()
        messages.success(request, "Your account has been deleted successfully.")
        return redirect('home')  # Redirect to login page or homepage

    return redirect('profile')

@login_required
def applications_list(request):
    organization = get_object_or_404(Organization, user=request.user)
    applications = TaskApplication.objects.filter(task__organization=organization).select_related('volunteer', 'task')
    return render(request, 'organizations/applications_list.html', {'applications': applications})

@login_required
def update_application_status(request, application_id, status):
    application = get_object_or_404(TaskApplication, id=application_id, task__organization__user=request.user)
    
    if status not in ['Accepted', 'Rejected']:
        messages.error(request, "Invalid status.")
        return redirect('applications_list')

    application.status = status
    application.save()
    #messages.success(request, f"Application for '{application.task.title}' updated to {status}.")
    return redirect('applications_list')

from volunteers_app.models import Volunteer

def view_volunteer_profile(request, volunteer_id):
    volunteer = get_object_or_404(Volunteer, id=volunteer_id)
    return render(request, 'organizations/org_view_volunteer_profile.html', {'volunteer': volunteer})
