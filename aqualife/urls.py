from django.contrib import admin
from django.urls import path, include
from especes import views as especes_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', especes_views.home, name='home'),
    path('bassins/', include('bassins.urls')),
    path('especes/', include('especes.urls')),
]