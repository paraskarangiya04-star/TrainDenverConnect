from django.shortcuts import render
from programs.models import Program

def home(request):
    return render(request,'core/home.html')

def about(request):
    return render(request,'core/about.html')

def programs(request):
    active_programs=Program.objects.filter(
        is_active=True
    ).order_by('name')
    
    return render(
        request,
        'core/programs.html',
        {'programs':active_programs}
    )

def workout(request):
    return render(request,'core/workout.html')

def coaches(request):
    return render(request,'core/coaches.html')

def contact(request):
    return render(request,'core/contact.html')
