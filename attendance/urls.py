from django.urls import path
from django.http import HttpResponse

def attendance_home(request):
    return HttpResponse("Attendance App is Working!")

urlpatterns = [
    path('', attendance_home, name='attendance_home'),
]