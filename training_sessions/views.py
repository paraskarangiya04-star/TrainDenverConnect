
from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import SessionReservationForm


def sessions_home(request):

    if request.method == 'POST':
        form = SessionReservationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your training session has been reserved successfully!'
            )

            return redirect('sessions_home')

    else:
        form = SessionReservationForm()

    return render(
        request,
        'training_sessions/reservation.html',
        {'form': form}
    )
