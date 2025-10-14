from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib import messages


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