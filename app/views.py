from django.shortcuts import render, redirect
from .models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
# Create your views here.

def Login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')
        
        print("Username:", username)
        print("Password:", password)
        print("Role:", role)
        print("User found in DB:", User.objects.filter(username=username).exists())

        
        user = authenticate(request, username=username, password=password)
        print(user)
        if user is not None:
            if user.role != role:
                messages.error(request, "You do not have permission for this role!")
                return render(request, 'login.html')
                
            login(request, user)
            
            if user.role== 'doctor':
                messages.success(request, f"Login {user} Successfully !")
                return redirect('doctor_dashboard')
            elif user.role == 'nurse':
                messages.success(request, f"Login {user} Successfully !")
                return redirect('nurse_dashboard')
        else:
            messages.error(request, "Invalid username or password")
        
    return render(request, 'login.html')


def LogoutView(request):
    user = request.user
    logout(request)
    messages.success(request, f"Logout {user} Successfully !")
    return redirect('login')
