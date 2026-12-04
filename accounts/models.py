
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
