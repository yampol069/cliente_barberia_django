from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('reservar/', views.reservar_turno, name='reservar_turno'),
    path('cancelar/<int:turno_id>/', views.cancelar_turno, name='cancelar_turno'),
    path('perfil/', views.perfil, name='perfil'),
]