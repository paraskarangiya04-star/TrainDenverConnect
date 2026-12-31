
from django.contrib import admin
from .models import Workout


@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'program',
        'duration',
        'level',
        'is_active',
    )

    list_filter = (
        'level',
        'is_active',
        'program',
    )

    search_fields = (
        'name',
        'description',
    )
