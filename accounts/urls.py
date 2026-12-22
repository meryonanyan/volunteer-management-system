from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('home/', views.home, name='home'),
    path('logout/', views.logout_view, name='logout'),

    path('profile/', views.volunteer_profile, name='volunteer_profile'),
    path('profile/edit/', views.edit_volunteer_profile, name='edit_volunteer_profile'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path(
    'documents/<int:pk>/download/',
    views.download_volunteer_document,
    name='download_volunteer_document'
),
]