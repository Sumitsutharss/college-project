from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('quiz.urls')),
    path('users/', include('users.urls')),
    path('results/', include('results.urls')),
]
