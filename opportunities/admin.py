
from django.contrib import admin
from .models import Opportunity, Application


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
