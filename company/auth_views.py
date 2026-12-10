from functools import wraps
from django.contrib import messages
from django.shortcuts import redirect, render

from .auth_forms import LoginForm, RegisterForm
from .auth_store import authenticate_in_memory, get_logged_in_user, register_user


def login_required_memory(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not get_logged_in_user(request):
            return redirect("login")
        return view_func(request, *args, **kwargs)
    return _wrapped


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"]
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]

            register_user(username=username, email=email, password=password)
            request.session["auth_username"] = username
            messages.success(request, f"Registration was successful! Welcome, {username}.")
            return redirect("home")
    else:
        form = RegisterForm()

    return render(request, "register.html", {
        "title": "Registration",
        "form": form,
        "current_user": get_logged_in_user(request),
    })


def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data["username"].strip()
            password = form.cleaned_data["password"]
            user = authenticate_in_memory(username, password)
            if user:
                request.session["auth_username"] = username
                return redirect("home")
            form.add_error(None, "Incorrect username or password.")
    else:
        form = LoginForm()

    return render(request, "login.html", {
        "title": "Login",
        "form": form,
        "current_user": get_logged_in_user(request),
    })


def logout_view(request):
    request.session.pop("auth_username", None)
    return redirect("login")
