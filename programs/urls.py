from django.urls import path
from django.http import HttpResponse

def programs_home(request):
    return HttpResponse("Programs App is Working!")

urlpatterns = [
    path('', programs_home, name='programs_home'),
]