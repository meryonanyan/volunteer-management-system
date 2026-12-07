
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import User, VolunteerProfile


@receiver(post_save, sender=User)
def create_volunteer_profile(sender, instance, created, **kwargs):
    if created and instance.role == User.Role.VOLUNTEER:
        VolunteerProfile.objects.create(
            user=instance,
            first_name=instance.first_name,
            last_name=instance.last_name,
        )
