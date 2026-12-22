
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.core.exceptions import PermissionDenied

from .models import (
    Opportunity,
    Application,
    VolunteerParticipation,
    VolunteerDocument,
)
from .forms import (
    OpportunityForm,
    ApplicationForm,
    ParticipationForm,
    VolunteerDocumentUploadForm,
)


def opportunity_list(request):
    opportunities = Opportunity.objects.filter(
        is_active=True
    ).order_by('-created_at')

    return render(
        request,
        'opportunities/opportunity_list.html',
        {'opportunities': opportunities}
    )


def opportunity_detail(request, pk):
    opportunity = get_object_or_404(
        Opportunity,
        pk=pk,
        is_active=True
    )

    already_applied = False

    if request.user.is_authenticated:
        already_applied = Application.objects.filter(
            opportunity=opportunity,
            volunteer=request.user
        ).exists()

    return render(
        request,
        'opportunities/opportunity_detail.html',
        {
            'opportunity': opportunity,
            'already_applied': already_applied,
        }
    )


@login_required
def opportunity_create(request):
    if request.user.role != 'ORGANIZATION':
        raise PermissionDenied

    if request.method == 'POST':
        form = OpportunityForm(request.POST)

        if form.is_valid():
            opportunity = form.save(commit=False)
            opportunity.organization = request.user
            opportunity.save()

            messages.success(
                request,
                'Կամավորական հնարավորությունը հաջողությամբ ստեղծվեց։'
            )

            return redirect('opportunity_list')
    else:
        form = OpportunityForm()

    return render(
        request,
        'opportunities/opportunity_form.html',
        {'form': form, 'page_title': 'Ստեղծել հնարավորություն'}
    )


@login_required
def opportunity_update(request, pk):
    if request.user.role != 'ORGANIZATION':
        raise PermissionDenied

    opportunity = get_object_or_404(
        Opportunity,
        pk=pk,
        organization=request.user
    )

    if request.method == 'POST':
        form = OpportunityForm(request.POST, instance=opportunity)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Կամավորական հնարավորությունը հաջողությամբ խմբագրվեց։'
            )

            return redirect('opportunity_detail', pk=opportunity.pk)
    else:
        form = OpportunityForm(instance=opportunity)

    return render(
        request,
        'opportunities/opportunity_form.html',
        {
            'form': form,
            'page_title': 'Խմբագրել հնարավորությունը'
        }
    )


@login_required
def opportunity_delete(request, pk):
    if request.user.role != 'ORGANIZATION':
        raise PermissionDenied

    opportunity = get_object_or_404(
        Opportunity,
        pk=pk,
        organization=request.user
    )

    if request.method == 'POST':
        opportunity.delete()

        messages.success(
            request,
            'Կամավորական հնարավորությունը հաջողությամբ ջնջվեց։'
        )

        return redirect('opportunity_list')

    return render(
        request,
        'opportunities/opportunity_confirm_delete.html',
        {'opportunity': opportunity}
    )

@login_required
def apply_to_opportunity(request, pk):

    if request.user.role != 'VOLUNTEER':
        raise PermissionDenied

    opportunity = get_object_or_404(
        Opportunity,
        pk=pk,
        is_active=True
    )

    if Application.objects.filter(
        opportunity=opportunity,
        volunteer=request.user
    ).exists():

        messages.warning(
            request,
            'Դուք արդեն դիմել եք այս հնարավորությանը։'
        )

        return redirect(
            'opportunity_detail',
            pk=opportunity.pk
        )

    if request.method == 'POST':
        form = ApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.opportunity = opportunity
            application.volunteer = request.user
            application.save()

            messages.success(
                request,
                'Ձեր դիմումը հաջողությամբ ուղարկվեց։'
            )

            return redirect(
                'opportunity_detail',
                pk=opportunity.pk
            )
    else:
        form = ApplicationForm()

    return render(
        request,
        'opportunities/application_form.html',
        {
            'form': form,
            'opportunity': opportunity
        }
    )

@login_required
def organization_applications(request):

    if request.user.role != 'ORGANIZATION':
        raise PermissionDenied

    applications = Application.objects.filter(
        opportunity__organization=request.user
    ).select_related(
        'opportunity',
        'volunteer'
    )

    return render(
        request,
        'opportunities/organization_applications.html',
        {
            'applications': applications
        }
    )



@login_required
def update_application_status(request, pk):

    if request.user.role != 'ORGANIZATION':
        raise PermissionDenied

    if request.method != 'POST':
        raise PermissionDenied

    application = get_object_or_404(
        Application,
        pk=pk,
        opportunity__organization=request.user
    )

    status = request.POST.get('status')

    if status not in [
        Application.Status.ACCEPTED,
        Application.Status.REJECTED
    ]:
        raise PermissionDenied

    application.status = status
    application.save(update_fields=['status'])

    messages.success(
        request,
        'Դիմումի կարգավիճակը հաջողությամբ փոփոխվեց։'
    )

    return redirect('organization_applications')


@login_required
def organization_dashboard(request):

    if request.user.role != 'ORGANIZATION':
        raise PermissionDenied

    opportunities = Opportunity.objects.filter(
        organization=request.user
    ).order_by('-created_at')

    return render(
        request,
        'opportunities/organization_dashboard.html',
        {
            'opportunities': opportunities
        }
    )

@login_required
def record_participation(request, application_id):
    if request.user.role != 'ORGANIZATION':
        raise PermissionDenied

    application = get_object_or_404(
        Application,
        pk=application_id,
        opportunity__organization=request.user,
        status=Application.Status.ACCEPTED
    )

    participation = getattr(application, 'participation', None)

    if request.method == 'POST':
        form = ParticipationForm(request.POST, instance=participation)

        if form.is_valid():
            participation = form.save(commit=False)
            participation.application = application

            # Եթե ժամերը խմբագրվում են, կրկին պետք է հաստատել։
            participation.is_confirmed = False
            participation.confirmed_at = None

            participation.save()

            messages.success(
                request,
                'Կամավորի մասնակցության ժամերը հաջողությամբ գրանցվեցին։'
            )
            return redirect('organization_applications')

    else:
        form = ParticipationForm(instance=participation)

    return render(
        request,
        'opportunities/participation_form.html',
        {
            'form': form,
            'application': application,
        }
    )

@login_required
def upload_volunteer_documents(request, pk):

    if request.user.role != 'ORGANIZATION':
        raise PermissionDenied

    opportunity = get_object_or_404(
        Opportunity,
        pk=pk,
        organization=request.user
    )

    accepted_applications = Application.objects.filter(
        opportunity=opportunity,
        status=Application.Status.ACCEPTED
    ).select_related('volunteer')

    volunteers = [
        application.volunteer
        for application in accepted_applications
    ]

    if request.method == 'POST':
        form = VolunteerDocumentUploadForm(
            request.POST,
            request.FILES
        )

        files = request.FILES.getlist('files')
        volunteer_ids = request.POST.getlist('volunteer_ids')

        if form.is_valid():

            if not files:
                messages.error(
                    request,
                    'Խնդրում ենք ընտրել առնվազն մեկ ֆայլ։'
                )

            elif len(files) != len(volunteer_ids):
                messages.error(
                    request,
                    'Յուրաքանչյուր ֆայլի համար պետք է ընտրել կամավոր։'
                )

            else:
                valid_volunteer_ids = {
                    volunteer.id for volunteer in volunteers
                }

                selected_ids = []

                for volunteer_id in volunteer_ids:
                    try:
                        selected_id = int(volunteer_id)
                    except (ValueError, TypeError):
                        selected_ids = []
                        break

                    if selected_id not in valid_volunteer_ids:
                        selected_ids = []
                        break

                    selected_ids.append(selected_id)

                if not selected_ids:
                    messages.error(
                        request,
                        'Ընտրված կամավորները վավեր չեն։'
                    )

                else:
                    for uploaded_file, volunteer_id in zip(
                        files,
                        selected_ids
                    ):
                        VolunteerDocument.objects.create(
                            opportunity=opportunity,
                            volunteer_id=volunteer_id,
                            file=uploaded_file
                        )

                    messages.success(
                        request,
                        'Փաստաթղթերը հաջողությամբ վերբեռնվեցին։'
                    )

                    return redirect(
                        'upload_volunteer_documents',
                        pk=opportunity.pk
                    )

    else:
        form = VolunteerDocumentUploadForm()

    return render(
        request,
        'opportunities/volunteer_document_upload.html',
        {
            'form': form,
            'opportunity': opportunity,
            'volunteers': volunteers,
        }
    )