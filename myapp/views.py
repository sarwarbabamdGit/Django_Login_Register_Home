from django.shortcuts import redirect, render
from . import models

# Create your views here.

def home(request):
    return render(request, 'home.html')

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = models.User.objects.get(username=username, password=password)
            request.session['username'] = user.username
            return render(request, 'home.html', {'username': username.title()})
        except models.User.DoesNotExist:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')

def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        models.User.objects.create(
            username=username,
            email=email,
            password=password
        )
        return redirect('login')
       
    return render(request, 'register.html')

def logout(request):
    request.session.flush()
    return redirect('login')
