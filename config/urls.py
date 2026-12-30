
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Public website
    path('', include('core.urls')),

    # Application routes
    path('accounts/', include('accounts.urls')),
    path('members/', include('members.urls')),
    path('coach-management/', include('coaches.urls')),
    path('sessions/', include('training_sessions.urls')),
    path('workouts/', include('workouts.urls')),
    path('attendance/', include('attendance.urls')),
    path('progress/', include('progress.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
