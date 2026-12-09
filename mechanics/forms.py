from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _

from .security import sanitize_plain_text


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label=_("Email"))

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_username(self):
        username = sanitize_plain_text(self.cleaned_data["username"], max_length=150)
        if not username:
            raise forms.ValidationError(_("Enter a username."))
        return username

    def clean_email(self):
        email = sanitize_plain_text(self.cleaned_data["email"], max_length=254).lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(_("This email is already registered."))
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(label=_("Username"), max_length=150)
    password = forms.CharField(label=_("Password"), widget=forms.PasswordInput)


class CommentForm(forms.Form):
    body = forms.CharField(
        label="",
        widget=forms.Textarea(
            attrs={
                "rows": 3,
                "maxlength": 2000,
                "placeholder": _("Write a comment…"),
                "class": "comment-input",
            }
        ),
        max_length=2000,
        min_length=3,
    )

    def clean_body(self):
        body = sanitize_plain_text(self.cleaned_data["body"], max_length=2000)
        if len(body) < 3:
            raise forms.ValidationError(_("Comment is too short."))
        return body


class RatingForm(forms.Form):
    score = forms.IntegerField(min_value=1, max_value=5)
