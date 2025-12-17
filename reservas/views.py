from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Reserva
from canchas.models import Cancha
from django.contrib import messages
from datetime import datetime
import uuid

# Create your views here.

def es_admin(user):
    return user.is_authenticated and user.rol == 'admin'

def es_trabajador(user):
    return user.is_authenticated and user.rol == 'trabajador'

@login_required
def crear_reserva(request):
    if request.method == 'POST':
        cancha_id = request.POST.get('cancha')
        fecha = request.POST.get('fecha')
        hora_inicio = request.POST.get('hora_inicio')
        hora_fin = request.POST.get('hora_fin')

        if not all([cancha_id, fecha, hora_inicio, hora_fin]):
            messages.error(request, "Todos los campos son obligatorios.")
            return redirect('crear_reserva')

        try:
            fecha_obj = datetime.strptime(fecha, "%Y-%m-%d").date()
        except ValueError:
            messages.error(request, "La fecha ingresada no es válida.")
            return redirect('crear_reserva')

        try:
            hora_inicio_obj = datetime.strptime(hora_inicio, "%H:%M").time()
            hora_fin_obj = datetime.strptime(hora_fin, "%H:%M").time()
        except ValueError:
            messages.error(request, "Las horas deben estar en formato HH:MM.")
            return redirect('crear_reserva')

        if hora_inicio_obj >= hora_fin_obj:
            messages.error(request, "La hora de inicio debe ser anterior a la hora de fin.")
            return redirect('crear_reserva')

        if fecha_obj < datetime.now().date():
            messages.error(request, "No puedes reservar en fechas pasadas.")
            return redirect('crear_reserva')

        cancha = get_object_or_404(Cancha, id=cancha_id)

        if cancha.estado != 'activa':
            messages.error(request, "La cancha seleccionada no está disponible.")
            return redirect('crear_reserva')

        conflictos = Reserva.objects.filter(
            cancha=cancha,
            fecha=fecha_obj,
            hora_inicio__lt=hora_fin_obj,
            hora_fin__gt=hora_inicio_obj
        )
        if conflictos.exists():
            messages.error(request, "Ya existe una reserva en ese horario para esta cancha.")
            return redirect('crear_reserva')

        reservas_usuario = Reserva.objects.filter(usuario=request.user, fecha=fecha_obj)
        if reservas_usuario.count() >= 3:
            messages.error(request, "Ya tienes 3 reservas para ese día.")
            return redirect('crear_reserva')

        codigo = str(uuid.uuid4())[:8]
        Reserva.objects.create(
            usuario=request.user,
            cancha=cancha,
            fecha=fecha_obj,
            hora_inicio=hora_inicio_obj,
            hora_fin=hora_fin_obj,
            codigo_reserva=codigo
        )
        messages.success(request, "Reserva creada exitosamente.")
        return redirect('mis_reservas')

    canchas = Cancha.objects.filter(estado='activa')
    return render(request, 'reservas/crear.html', {'canchas': canchas})

@login_required
def mis_reservas(request):
    reservas = Reserva.objects.filter(usuario=request.user)
    return render(request, 'reservas/mis_reservas.html', {'reservas': reservas})

@login_required
@user_passes_test(lambda u: es_admin(u) or es_trabajador(u))
def panel_reservas(request):
    reservas = Reserva.objects.all()
    return render(request, 'reservas/panel.html', {'reservas': reservas})