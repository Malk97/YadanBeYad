# organizations_app/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import OrganizationSignupForm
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

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        org = form.save(commit=False)
        org.user = user
        org.save()

        messages.success(request, "Organization account created successfully")
        return redirect('login', role='organization')

    form = OrganizationSignupForm()
    return render(request, 'accounts_app/signup_organization.html', {'form': form})
