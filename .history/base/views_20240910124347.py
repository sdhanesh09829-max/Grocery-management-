from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages

def home(request):
    return render(request, 'base/home.html')



def dash_view(request):
    return render(request, 'base/port.html')

def login_view(request):
    if request.method == 'POST':
        staff_id = request.POST['staff_id']
        password = request.POST['password']
        user = authenticate(request, staff_id=staff_id, password=password)
        if user is not None:
            login(request, user)
            return redirect('dash_view')  # Replace with your desired redirect page
        else:
            messages.error(request, 'Invalid Staff ID or Password')

    return render(request, 'base/home.html')


def logout_view(request):
    logout(request)
    return redirect('base/home.html')

