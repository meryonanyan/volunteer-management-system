
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegistrationForm(UserCreationForm):

    role = forms.ChoiceField(
        choices=[
            (User.Role.VOLUNTEER, 'Volunteer'),
            (User.Role.ORGANIZATION, 'Organization'),
        ],
        widget=forms.RadioSelect
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'role',
            'password1',
            'password2',
        ]
