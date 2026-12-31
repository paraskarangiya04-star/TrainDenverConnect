
from django.urls import path
from . import views

urlpatterns = [
    path('', views.sessions_home, name='sessions_home'),
]
