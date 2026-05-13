from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('lotes/', views.lotes, name='lotes'),
    path('lotes/verificar/', views.verificar_lotes, name='verificar_lotes'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('campanhas/', views.campanhas, name='campanhas'),
    path('comprar/', views.comprar, name='comprar'),
    path ('campanha/', views.campanha, name='campanha'),
]