
from django.contrib import admin
from .models import (
    Opportunity,
    Application,
    VolunteerParticipation,
    VolunteerDocument,
)


@admin.register(Opportunity)
class OpportunityAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'organization',
        'location',
        'start_date',
        'end_date',
        'is_active',
    )

    list_filter = ('is_active', 'start_date', 'created_at')

    search_fields = ('title', 'description', 'organization__username')


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'volunteer',
        'opportunity',
        'phone',
        'status',
        'applied_at',
    )

    list_filter = ('status', 'applied_at')

    search_fields = (
        'volunteer__username',
        'opportunity__title',
        'phone',
    )

    readonly_fields = ('applied_at',)

@admin.register(VolunteerParticipation)
class VolunteerParticipationAdmin(admin.ModelAdmin):

    list_display = (
        'application',
        'hours_worked',
        'participation_date',
        'is_confirmed',
        'confirmed_at',
    )

    list_filter = (
        'is_confirmed',
        'participation_date',
    )

    search_fields = (
        'application__volunteer__username',
        'application__opportunity__title',
    )

    readonly_fields = (
        'created_at',
        'confirmed_at',
    )

@admin.register(VolunteerDocument)
class VolunteerDocumentAdmin(admin.ModelAdmin):

    list_display = (
        'volunteer',
        'opportunity',
        'file',
        'uploaded_at',
    )

    list_filter = (
        'uploaded_at',
        'opportunity',
    )

    search_fields = (
        'volunteer__username',
        'opportunity__title',
        'opportunity__organization__username',
    )

    readonly_fields = ('uploaded_at',)