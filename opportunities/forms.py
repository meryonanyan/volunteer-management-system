
from django import forms
from .models import (
    Opportunity,
    Application,
    VolunteerParticipation,
    VolunteerDocument,
)


class OpportunityForm(forms.ModelForm):

    class Meta:
        model = Opportunity

        fields = [
            'title',
            'description',
            'location',
            'required_skills',
            'start_date',
            'end_date',
            'is_active',
        ]

        widgets = {
            'start_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'end_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 5}
            ),
            'required_skills': forms.Textarea(
                attrs={'rows': 3}
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date and end_date < start_date:
            raise forms.ValidationError(
                'Ավարտի ամսաթիվը չի կարող նախորդել մեկնարկի ամսաթվին։'
            )

        return cleaned_data

class ApplicationForm(forms.ModelForm):

    class Meta:
        model = Application

        fields = [
            'phone',
            'message',
        ]

        widgets = {
            'phone': forms.TextInput(
                attrs={
                    'placeholder': 'Մուտքագրեք հեռախոսահամարը'
                }
            ),
            'message': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Ինչո՞ւ եք ցանկանում մասնակցել։'
                }
            ),
        }


class ParticipationForm(forms.ModelForm):

    class Meta:
        model = VolunteerParticipation

        fields = [
            'hours_worked',
            'participation_date',
        ]

        widgets = {
            'hours_worked': forms.NumberInput(
                attrs={
                    'min': '0',
                    'step': '0.25',
                    'placeholder': 'Մուտքագրեք ժամերի քանակը'
                }
            ),
            'participation_date': forms.DateInput(
                attrs={
                    'type': 'date'
                }
            ),
        }

class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):

    widget = MultipleFileInput

    def clean(self, data, initial=None):

        single_file_clean = super().clean

        if isinstance(data, (list, tuple)):
            if not data:
                raise forms.ValidationError(
                    'Խնդրում ենք ընտրել առնվազն մեկ ֆայլ։'
                )

            result = [
                single_file_clean(file, initial)
                for file in data
            ]

        else:
            result = single_file_clean(data, initial)

        return result


class VolunteerDocumentUploadForm(forms.Form):

    files = MultipleFileField(
        label='Ընտրել հավաստագրերը',
        required=True
    )