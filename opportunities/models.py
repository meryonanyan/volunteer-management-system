from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator

class Opportunity(models.Model):

    organization = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='opportunities'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    location = models.CharField(max_length=255)

    required_skills = models.TextField(blank=True)

    start_date = models.DateField()

    end_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title



class Application(models.Model):

    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        ACCEPTED = 'ACCEPTED', 'Accepted'
        REJECTED = 'REJECTED', 'Rejected'

    opportunity = models.ForeignKey(
        Opportunity,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    volunteer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    phone = models.CharField(max_length=20)

    message = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['opportunity', 'volunteer'],
                name='unique_volunteer_application'
            )
        ]
        ordering = ['-applied_at']

    def __str__(self):
        return f'{self.volunteer.username} - {self.opportunity.title}'

class VolunteerParticipation(models.Model):

    application = models.OneToOneField(
        Application,
        on_delete=models.CASCADE,
        related_name='participation'
    )

    hours_worked = models.DecimalField(
        max_digits=6,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)]
    )

    participation_date = models.DateField()

    is_confirmed = models.BooleanField(default=False)

    confirmed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f'{self.application.volunteer.username} - '
            f'{self.hours_worked} ժամ'
        )


class VolunteerDocument(models.Model):

    opportunity = models.ForeignKey(
        Opportunity,
        on_delete=models.CASCADE,
        related_name='volunteer_documents'
    )

    volunteer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='volunteer_documents'
    )

    file = models.FileField(
        upload_to='volunteer_documents/'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (
            f'{self.volunteer.username} - '
            f'{self.opportunity.title}'
        )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['opportunity', 'volunteer'],
                name='unique_volunteer_document_per_opportunity'
            )
        ]