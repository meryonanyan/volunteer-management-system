from django.urls import path
from . import views


urlpatterns = [
    path('', views.opportunity_list, name='opportunity_list'),

    path(
        'create/',
        views.opportunity_create,
        name='opportunity_create'
    ),

    path(
        '<int:pk>/',
        views.opportunity_detail,
        name='opportunity_detail'
    ),

    path(
        '<int:pk>/edit/',
        views.opportunity_update,
        name='opportunity_update'
    ),

    path(
        '<int:pk>/delete/',
        views.opportunity_delete,
        name='opportunity_delete'
    ),

    path(
        '<int:pk>/apply/',
        views.apply_to_opportunity,
        name='apply_to_opportunity'
    ),

    path(
    'organization/applications/',
    views.organization_applications,
    name='organization_applications'
    ),

    path(
        'applications/<int:pk>/status/',
        views.update_application_status,
        name='update_application_status'
    ),

    path(
        'organization/dashboard/',
        views.organization_dashboard,
        name='organization_dashboard'
    ),

    path(
        'organization/opportunities/<int:pk>/documents/upload/',
        views.upload_volunteer_documents,
        name='upload_volunteer_documents'
    ),
]