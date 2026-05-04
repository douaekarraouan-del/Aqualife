from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='bassins_index'),
    path('<int:bassin_id>/', views.detail, name='bassins_detail'),
]