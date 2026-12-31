
from django import forms
from .models import SessionReservation, TrainingSession


class SessionReservationForm(forms.ModelForm):

    class Meta:
        model = SessionReservation

        fields = [
            'session',
            'member_name',
            'email',
            'phone',
        ]

        widgets = {
            'session': forms.Select(
                attrs={'class': 'form-control'}
            ),
            'member_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your full name'
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your email'
                }
            ),
            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your phone number'
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Show only active training sessions
        self.fields['session'].queryset = (
            TrainingSession.objects.filter(
                is_active=True
            ).order_by('session_date', 'session_time')
        )

    # Validate duplicate reservations and session capacity
    def clean(self):
        cleaned_data = super().clean()

        session = cleaned_data.get('session')
        email = cleaned_data.get('email')

        if session and email:

            # Check existing active reservation
            existing_reservation = SessionReservation.objects.filter(
                session=session,
                email__iexact=email
            ).exclude(
                status='Cancelled'
            ).exists()

            if existing_reservation:
                self.add_error(
                    'session',
                    "You have already reserved this training session."
                )
                return cleaned_data

            # Check session capacity
            booked_seats = SessionReservation.objects.filter(
                session=session
            ).exclude(
                status='Cancelled'
            ).count()

            if booked_seats >= session.capacity:
                self.add_error(
                    'session',
                    "Sorry, this session is fully booked."
                )

        return cleaned_data
