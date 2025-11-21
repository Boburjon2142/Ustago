from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect, render

from masters.models import MasterProfile

from .forms import LoginForm, RegistrationForm
from .models import CustomUser


class UserLoginView(LoginView):
    authentication_form = LoginForm
    template_name = "accounts/login.html"


class UserLogoutView(LogoutView):
    next_page = "core:home"


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user.role == CustomUser.ROLE_MASTER:
                MasterProfile.objects.get_or_create(user=user)
            login(request, user)
            messages.success(request, "Hisob muvaffaqiyatli yaratildi.")
            if user.role == CustomUser.ROLE_MASTER:
                return redirect("masters:dashboard")
            return redirect("core:home")
    else:
        form = RegistrationForm()
    return render(request, "accounts/register.html", {"form": form})


@login_required
def profile_redirect(request):
    if request.user.is_master():
        return redirect("masters:dashboard")
    return redirect("orders:client_dashboard")
