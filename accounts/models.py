
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    class Role(models.TextChoices):
        VOLUNTEER = 'VOLUNTEER', 'Volunteer'
        ORGANIZATION = 'ORGANIZATION', 'Organization'
        ADMINISTRATOR = 'ADMINISTRATOR', 'Administrator'

    email = models.EmailField(unique=True)

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.VOLUNTEER
    )

    def __str__(self):
        return self.username


class VolunteerProfile(models.Model):
    user = models.OneToOneField(
        'accounts.User',
        on_delete=models.CASCADE,
        related_name='volunteer_profile'
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.PositiveIntegerField(null=True, blank=True)
    bio = models.TextField(blank=True)
    skills = models.TextField(blank=True)
    interests = models.TextField(blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
