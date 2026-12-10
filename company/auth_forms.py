from django import forms
from django.core.exceptions import ValidationError

from .auth_store import USERS_DB


class RegisterForm(forms.Form):
    username = forms.CharField(
        label="Login",
        max_length=50,
        widget=forms.TextInput(attrs={"placeholder": "Come up with a username"}),
    )
    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={"placeholder": "name@example.com"}),
    )
    password = forms.CharField(
        label="Password",
        min_length=6,
        widget=forms.PasswordInput(attrs={"placeholder": "At least 6 characters"}),
    )
    password_confirm = forms.CharField(
        label="Password Confirmation",
        min_length=6,
        widget=forms.PasswordInput(attrs={"placeholder": "Re-enter your password"}),
    )

    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        if not username:
            raise ValidationError("Enter your username.")
        if username in USERS_DB:
            raise ValidationError("A user with this username is already registered.")
        return username

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")
        if password and password_confirm and password != password_confirm:
            self.add_error("password_confirm", "The passwords do not match.")
        return cleaned_data


class LoginForm(forms.Form):
    username = forms.CharField(
        label="Login",
        max_length=50,
        widget=forms.TextInput(attrs={"placeholder": "Your username"}),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"placeholder": "Your password"}),
    )