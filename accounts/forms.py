
from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User, VolunteerProfile


class RegistrationForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'role',
        ]


class VolunteerProfileForm(forms.ModelForm):

    class Meta:
        model = VolunteerProfile

        fields = [
            'first_name',
            'last_name',
            'age',
            'bio',
            'skills',
            'interests',
        ]

        labels = {
            'first_name': 'Անուն',
            'last_name': 'Ազգանուն',
            'age': 'Տարիք',
            'bio': 'Իմ մասին',
            'skills': 'Հմտություններ',
            'interests': 'Հետաքրքրություններ',
        }

        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
            'skills': forms.Textarea(attrs={'rows': 3}),
            'interests': forms.Textarea(attrs={'rows': 3}),
        }
