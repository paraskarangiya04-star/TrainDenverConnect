
from django.contrib import admin
from .models import TrainingSession, SessionReservation


@admin.register(TrainingSession)
class TrainingSessionAdmin(admin.ModelAdmin):
    list_display = (
        'program',
        'coach',
        'session_date',
        'session_time',
        'capacity',
        'is_active',
    )

    list_filter = ('is_active', 'session_date')

    search_fields = ('program__name', 'coach__name')


@admin.register(SessionReservation)
class SessionReservationAdmin(admin.ModelAdmin):
    list_display = (
        'member_name',
        'session',
        'email',
        'phone',
        'status',
        'booked_at',
    )

    list_filter = ('status', 'booked_at')

    search_fields = ('member_name', 'email', 'phone')
