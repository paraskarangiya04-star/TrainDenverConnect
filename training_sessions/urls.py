from django.urls import path
from django.http import HttpResponse

def sessions_home(request):
    return HttpResponse("Training Sessions App is Working!")

urlpatterns = [
    path('', sessions_home, name='sessions_home'),
]