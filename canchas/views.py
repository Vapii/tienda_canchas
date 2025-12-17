from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Cancha
from django.contrib import messages

# Create your views here.

def es_admin(user):
    return user.is_authenticated and user.rol == 'admin'

def inicio(request):
    return render(request, 'canchas/inicio.html')

def lista_canchas(request):
    canchas = Cancha.objects.filter(estado='activa')
    return render(request, 'canchas/lista.html', {'canchas': canchas})

def detalle_cancha(request, id):
    cancha = get_object_or_404(Cancha, id=id)
    return render(request, 'canchas/detail.html', {'cancha': cancha})

@login_required
@user_passes_test(es_admin)
def crear_cancha(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        direccion = request.POST.get('direccion')
        precio = request.POST.get('precio')
        imagen = request.FILES.get('imagen')

        if not all([nombre, descripcion, direccion, precio]):
            messages.error(request, "Todos los campos son obligatorios.")
            return redirect('crear_cancha')

        try:
            precio_float = float(precio)
            if precio_float <= 0:
                messages.error(request, "El precio debe ser mayor a 0.")
                return redirect('crear_cancha')
        except ValueError:
            messages.error(request, "El precio debe ser un número válido.")
            return redirect('crear_cancha')

        Cancha.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            direccion=direccion,
            precio_por_hora=precio_float,
            imagen=imagen
        )
        messages.success(request, "Cancha creada exitosamente.")
        return redirect('lista_canchas')
    return render(request, 'canchas/crear.html')

@login_required
@user_passes_test(es_admin)
def editar_cancha(request, id):
    cancha = get_object_or_404(Cancha, id=id)
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        descripcion = request.POST.get('descripcion')
        direccion = request.POST.get('direccion')
        precio = request.POST.get('precio')
        imagen = request.FILES.get('imagen')

        if not all([nombre, descripcion, direccion, precio]):
            messages.error(request, "Todos los campos son obligatorios.")
            return redirect('editar_cancha', id=cancha.id)

        try:
            precio_float = float(precio)
            if precio_float <= 0:
                messages.error(request, "El precio debe ser mayor a 0.")
                return redirect('editar_cancha', id=cancha.id)
        except ValueError:
            messages.error(request, "El precio debe ser un número válido.")
            return redirect('editar_cancha', id=cancha.id)

        cancha.nombre = nombre
        cancha.descripcion = descripcion
        cancha.direccion = direccion
        cancha.precio_por_hora = precio_float
        if imagen:
            cancha.imagen = imagen
        cancha.save()
        messages.success(request, "Cancha actualizada exitosamente.")
        return redirect('detalle_cancha', id=cancha.id)
    return render(request, 'canchas/editar.html', {'cancha': cancha})