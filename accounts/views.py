
from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(
                request,
                f"Welcome back, {user.username}!"
            )

            if user.is_superuser or user.groups.filter(name='Admin').exists():
                return redirect('admin_dashboard')

            elif user.groups.filter(name='Lecturer').exists():
                return redirect('lecturer_dashboard')

            elif user.groups.filter(name='Student').exists():
                return redirect('student_dashboard')

            return redirect('dashboard')

        else:
            messages.error(request, "Invalid username or password.")

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')


@login_required
def dashboard(request):
    return render(
        request,
        'accounts/dashboard.html',
        {'user': request.user}
    )


@login_required
def lecturer_dashboard(request):
    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
    ):
        raise PermissionDenied

    return render(
        request,
        'accounts/lecturer_dashboard.html',
        {'user': request.user}
    )


@login_required
def admin_dashboard(request):
    if not (
        request.user.is_superuser
        or request.user.groups.filter(name='Admin').exists()
    ):
        raise PermissionDenied

    return render(
        request,
        'accounts/admin_dashboard.html',
        {'user': request.user}
    )


@login_required
def student_dashboard(request):
    if not (
        request.user.groups.filter(name='Student').exists()
        or request.user.is_superuser
    ):
        raise PermissionDenied

    return render(
        request,
        'accounts/dashboard.html',
        {'user': request.user}
    )
