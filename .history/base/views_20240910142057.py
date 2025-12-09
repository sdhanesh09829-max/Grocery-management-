from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from base.models import Faculty
from django.contrib import messages
from django.contrib.auth.hashers import check_password

def home(request):
    return render(request, 'base/home.html')

def dash_view(request):
    return render(request, 'base/port.html')

def login_view(request):
    if request.method == 'POST':
        staff_id = request.POST.get('staff_id')
        password = request.POST.get('password')
        user = Faculty.objects.all()
        print("dhajsdh",user)
        # Ensure staff_id is used to find the correct user
        try:
            print("password",password)
            user = Faculty.objects.get(staff_id=staff_id)  # Assuming staff_id is stored as username
            
            # Check if the password is correct
            if check_password(password, user.password):
                login(request, user)
                return redirect('dash_view')  # Redirect to the dashboard
            else:
                messages.error(request, 'Invalid Staff ID or Password')
        except User.DoesNotExist:
            messages.error(request, 'Invalid Staff ID or Password')

    return render(request, 'base/home.html')

def add_data(request):
    return render(request, 'base/data.html')

def view_data(request):
    return render(request, 'base/view.html')

def adddata(request):
    return render(request, 'base/used.html')

def logout_view(request):
    logout(request)  # This will log out the user
    return redirect('home')  # Redirect to home page after logout
