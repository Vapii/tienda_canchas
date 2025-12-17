from django import forms
from .models import Cancha

class CanchaForm(forms.ModelForm):
    class Meta:
        model = Cancha
        fields = ['nombre', 'descripcion', 'direccion', 'precio_por_hora', 'imagen']
