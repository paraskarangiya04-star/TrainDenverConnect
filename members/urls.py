from django.urls import path
from django.http import HttpResponse

def members_home(request):
    return HttpResponse("Members App is Working!")

urlpatterns = [
    path('', members_home, name='members_home'),
]