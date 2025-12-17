from django.shortcuts import render
from django.contrib.auth.decorators import login_required, user_passes_test
from usuarios.models import Usuario
from canchas.models import Cancha
from reservas.models import Reserva
from django.contrib import messages
# Create your views here.

def es_admin(user):
    return user.is_authenticated and user.rol == 'admin'

@login_required
@user_passes_test(es_admin)
def dashboard(request):
    try:
        total_reservas = Reserva.objects.count()
        ingresos = sum([r.cancha.precio_por_hora for r in Reserva.objects.filter(estado='confirmada')])
        canchas_ocupadas = Reserva.objects.filter(estado='confirmada').count()
        nuevos_clientes = Usuario.objects.filter(rol='cliente').count()
    except Exception as e:
        messages.error(request, f"Error al cargar el dashboard: {e}")
        total_reservas = ingresos = canchas_ocupadas = nuevos_clientes = 0

    context = {
        'total_reservas': total_reservas,
        'ingresos': ingresos,
        'canchas_ocupadas': canchas_ocupadas,
        'nuevos_clientes': nuevos_clientes,
    }
    return render(request, 'panel_admin/dashboard.html', context)

@login_required
@user_passes_test(es_admin)
def gestionar_usuarios(request):
    try:
        usuarios = Usuario.objects.all()
    except Exception as e:
        messages.error(request, f"Error al cargar usuarios: {e}")
        usuarios = []
    return render(request, 'panel_admin/usuarios.html', {'usuarios': usuarios})

@login_required
@user_passes_test(es_admin)
def gestionar_canchas(request):
    try:
        canchas = Cancha.objects.all()
    except Exception as e:
        messages.error(request, f"Error al cargar canchas: {e}")
        canchas = []
    return render(request, 'panel_admin/canchas.html', {'canchas': canchas})

@login_required
@user_passes_test(es_admin)
def gestionar_reservas(request):
    try:
        reservas = Reserva.objects.all()
    except Exception as e:
        messages.error(request, f"Error al cargar reservas: {e}")
        reservas = []
    return render(request, 'panel_admin/reservas.html', {'reservas': reservas})