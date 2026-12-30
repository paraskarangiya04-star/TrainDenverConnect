from django.contrib import admin
from .models import Coach


@admin.register(Coach)
class CoachAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'specialization',
        'experience',
        'is_approved',
        'created_at',
    )

    list_filter = ('is_approved', 'specialization')

    search_fields = ('name', 'specialization')
    
    
    
    
    
    
    
    
    