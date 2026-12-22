from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from opportunities.models import Application
from django.http import FileResponse
from opportunities.models import VolunteerDocument
from django.core.exceptions import PermissionDenied

from .forms import RegistrationForm, VolunteerProfileForm
from .models import VolunteerProfile, User

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    error = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        error = 'Սխալ օգտանուն կամ գաղտնաբառ։'

    return render(request, 'accounts/login.html', {'error': error})


@login_required
def home(request):
    return render(request, 'accounts/home.html')


def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def volunteer_profile(request):

    if request.user.role != User.Role.VOLUNTEER:
        return redirect('home')

    profile, created = VolunteerProfile.objects.get_or_create(
        user=request.user,
        defaults={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
        }
    )

    return render(
        request,
        'accounts/volunteer_profile.html',
        {'profile': profile}
    )


@login_required
def edit_volunteer_profile(request):

    if request.user.role != User.Role.VOLUNTEER:
        return redirect('home')

    profile, created = VolunteerProfile.objects.get_or_create(
        user=request.user,
        defaults={
            'first_name': request.user.first_name,
            'last_name': request.user.last_name,
        }
    )

    if request.method == 'POST':
        form = VolunteerProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('volunteer_profile')

    else:
        form = VolunteerProfileForm(instance=profile)

    return render(
        request,
        'accounts/edit_volunteer_profile.html',
        {'form': form}
    )


@login_required
def my_applications(request):

    if request.user.role != User.Role.VOLUNTEER:
        return redirect('home')

    applications = Application.objects.filter(
        volunteer=request.user
    ).select_related(
        'opportunity',
        'opportunity__organization'
    ).prefetch_related(
        'opportunity__volunteer_documents'
    )

    return render(
        request,
        'accounts/my_applications.html',
        {
            'applications': applications
        }
    )

@login_required
def download_volunteer_document(request, pk):

    if request.user.role != User.Role.VOLUNTEER:
        raise PermissionDenied

    document = get_object_or_404(
        VolunteerDocument,
        pk=pk,
        volunteer=request.user
    )

    return FileResponse(
        document.file.open('rb'),
        as_attachment=True,
        filename=document.file.name.split('/')[-1]
    )