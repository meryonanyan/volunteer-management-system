
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, VolunteerProfile


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'role',
        'is_staff',
        'is_active',
    )

    list_filter = ('role', 'is_staff', 'is_active')

    fieldsets = UserAdmin.fieldsets + (
        ('Additional Information', {
            'fields': ('role',)
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Information', {
            'fields': ('email', 'role')
        }),
    )

@admin.register(VolunteerProfile)
class VolunteerProfileAdmin(admin.ModelAdmin):

    list_display = (
        'first_name',
        'last_name',
        'age',
        'user',
    )

    search_fields = (
        'first_name',
        'last_name',
        'user__username',
        'user__email',
    )