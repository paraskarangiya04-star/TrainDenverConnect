from django.urls import path
from django.http import HttpResponse

def progress_home(request):
    return HttpResponse("Progress App is Working!")

urlpatterns = [
    path('', progress_home, name='progress_home'),
]