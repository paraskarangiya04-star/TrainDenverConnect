from django.contrib import admin
from .models import Program

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display=(
        'name',
        'level',
        'duration',
        'is_active',
        'created_at',
    )
    
    list_filter=('level','is_active')
    
    search_fields=('name','description')