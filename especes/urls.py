from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='especes_index'),
    path('recherche/', views.recherche, name='especes_recherche'),
    path('<int:espece_id>/', views.detail, name='especes_detail'),
]