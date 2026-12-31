
from coaches.models import Coach
from django.shortcuts import render, redirect
from django.contrib import messages
from programs.models import Program
from workouts.models import Workout
from .forms import ContactForm


def home(request):
    return render(request, 'core/home.html')


def about(request):
    return render(request, 'core/about.html')


def programs(request):
    active_programs = Program.objects.filter(
        is_active=True
    ).order_by('name')

    return render(
        request,
        'core/programs.html',
        {'programs': active_programs}
    )


def workout(request):
    active_workouts = Workout.objects.filter(
        is_active=True
    ).select_related('program').order_by('name')

    return render(
        request,
        'core/workout.html',
        {'workouts': active_workouts}
    )


def coaches(request):
    approved_coaches = Coach.objects.filter(
        is_approved=True
    ).order_by('name')

    return render(
        request,
        'core/coaches.html',
        {'coaches': approved_coaches}
    )


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your message has been sent successfully!'
            )
            return redirect('contact')
    else:
        form = ContactForm()

    return render(
        request,
        'core/contact.html',
        {'form': form}
    )
