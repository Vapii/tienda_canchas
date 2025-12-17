from django.db import models

# Create your models here.

class Cancha(models.Model):
    ESTADOS = (
        ('activa', 'Activa'),
        ('inactiva', 'Inactiva'),
        ('mantenimiento', 'Mantenimiento'),
    )
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    direccion = models.CharField(max_length=200)
    precio_por_hora = models.DecimalField(max_digits=8, decimal_places=0)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='activa')
    imagen = models.ImageField(upload_to='canchas/', blank=True, null=True)

    def __str__(self):
        return self.nombre
