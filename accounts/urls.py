from django.urls import path
from django.http import HttpResponse

def accounts_home(request):
    return HttpResponse("Accounts App is Working!")

urlpatterns = [
    path('', accounts_home, name='accounts_home'),
]