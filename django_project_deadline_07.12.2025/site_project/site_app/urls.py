from django.urls import path
from . import views

urlpatterns = [
    path('', views.characters_list, name='characters_list'),
    path('character/<int:pk>/', views.character_detail, name='character_detail'),
    path('starship/<int:pk>/', views.starship_detail, name='starship_detail'),
]