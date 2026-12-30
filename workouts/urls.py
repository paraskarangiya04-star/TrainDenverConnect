from django.urls import path
from django.http import HttpResponse

def workouts_home(request):
    return HttpResponse("Workouts App is Working!")

urlpatterns = [
    path('', workouts_home, name='workouts_home'),
]