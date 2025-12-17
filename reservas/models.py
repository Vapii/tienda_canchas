from django.db import models
from django.conf import settings
from canchas.models import Cancha

# Create your models here.

class Reserva(models.Model):
    ESTADOS = (
        ('pendiente', 'Pendiente'),
        ('confirmada', 'Confirmada'),
        ('cancelada', 'Cancelada'),
    )
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    cancha = models.ForeignKey(Cancha, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    codigo_reserva = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.cancha.nombre} - {self.fecha} {self.hora_inicio}"
