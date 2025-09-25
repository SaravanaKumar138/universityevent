from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from .forms import StudentSignUpForm, OrganizerSignUpForm
from django.contrib.auth.forms import AuthenticationForm

def student_register(request):
    if request.method == 'POST':
        form = StudentSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = StudentSignUpForm()
    return render(request, 'accounts/register.html', {'form': form, 'type': 'Student'})

def organizer_register(request):
    if request.method == 'POST':
        form = OrganizerSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = OrganizerSignUpForm()
    return render(request, 'accounts/register.html', {'form': form, 'type': 'Organizer'})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('home')
