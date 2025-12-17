from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),  # ← esta es la raíz
    path('lista/', views.lista_canchas, name='lista_canchas'),
    path('<int:id>/', views.detalle_cancha, name='detalle_cancha'),
    path('crear/', views.crear_cancha, name='crear_cancha'),
    path('editar/<int:id>/', views.editar_cancha, name='editar_cancha'),
]