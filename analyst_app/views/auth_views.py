from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

from analyst_app.forms import RegisterForm
from analyst_app.models import Portfolio


# ---------------- LOGIN ----------------
def login_view(request):

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("portfolio_page")
    else:
        form = AuthenticationForm()

    return render(request, "login.html", {"form": form})


# ---------------- REGISTER ----------------
def register_view(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            # создаём портфель автоматически
            Portfolio.objects.create(owner=user, name="Мой портфель")

            return redirect("portfolio_page")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


# ---------------- LOGOUT ----------------
def logout_view(request):
    logout(request)
    return redirect("home")


# ---------------- PROFILE ----------------
@login_required
def profile_view(request):
    return render(request, "profile.html")