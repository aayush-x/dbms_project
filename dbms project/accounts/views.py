from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import MemberProfile


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        if not username or not password:
            messages.error(request, 'Username and password are required')
            return redirect('register')
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')
        user = User.objects.create_user(username=username, email=email, password=password)
        MemberProfile.objects.create(user=user)
        messages.success(request, 'Registration successful. Please log in.')
        return redirect('home')
    return render(request, 'accounts/register.html')

# Create your views here.
