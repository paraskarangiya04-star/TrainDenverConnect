from django.urls import path
from django.http import HttpResponse

def coaches_home(request):
    return HttpResponse("Coaches App is Working!")

urlpatterns = [
    path('', coaches_home, name='coaches_home'),
]