from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('usuarios/', views.gestionar_usuarios, name='gestionar_usuarios'),
    path('canchas/', views.gestionar_canchas, name='gestionar_canchas'),
    path('reservas/', views.gestionar_reservas, name='gestionar_reservas'),
]
