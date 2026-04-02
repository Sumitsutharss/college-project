from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from results.models import QuizResult
from users.forms import LoginForm, RegisterForm
from users.models import UserProfile


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            messages.success(request, 'Account created successfully. Welcome!')
            return redirect('home')
        messages.error(request, 'Please fix the errors below and try again.')
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()

    return render(request, 'users/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


@login_required
def profile_view(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    results = QuizResult.objects.filter(student=request.user).order_by('-taken_at')

    average_percentage = 0
    if results.exists():
        total_percentage = sum(item.percentage for item in results)
        average_percentage = round(total_percentage / results.count(), 2)

    context = {
        'profile': profile,
        'results': results,
        'average_percentage': average_percentage,
    }
    return render(request, 'users/profile.html', context)
