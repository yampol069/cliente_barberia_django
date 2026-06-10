from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.utils import timezone
from .models import Cliente, Turno, Servicio, Barbero
from .forms import RegistroForm

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, '¡Registro exitoso! Bienvenido.')
            return redirect('dashboard')
    else:
        form = RegistroForm()
    return render(request, 'clientes/registro.html', {'form': form})

@login_required
def dashboard(request):
    cliente = request.user.cliente
    
    # Turnos próximos
    turnos_proximos = Turno.objects.filter(
        cliente=cliente,
        fecha__gte=timezone.now().date(),
        estado__in=['pendiente', 'confirmado']
    ).order_by('fecha', 'hora')
    
    # Historial
    historial = Turno.objects.filter(
        cliente=cliente,
        estado='completado'
    ).order_by('-fecha', '-hora')[:10]
    
    # Métricas
    turnos_este_mes = Turno.objects.filter(
        cliente=cliente,
        fecha__year=timezone.now().year,
        fecha__month=timezone.now().month
    ).count()
    
    # Servicios destacados
    servicios = Servicio.objects.filter(activo=True)[:4]
    
    context = {
        'cliente': cliente,
        'turnos_proximos': turnos_proximos,
        'historial': historial,
        'turnos_este_mes': turnos_este_mes,
        'servicios': servicios,
    }
    return render(request, 'clientes/dashboard.html', context)

@login_required
def reservar_turno(request):
    if request.method == 'POST':
        servicio_id = request.POST.get('servicio')
        barbero_id = request.POST.get('barbero')
        fecha = request.POST.get('fecha')
        hora = request.POST.get('hora')
        
        turno = Turno.objects.create(
            cliente=request.user.cliente,
            servicio_id=servicio_id,
            barbero_id=barbero_id,
            fecha=fecha,
            hora=hora,
            estado='pendiente'
        )
        messages.success(request, 'Turno reservado exitosamente')
        return redirect('dashboard')
    
    servicios = Servicio.objects.filter(activo=True)
    barberos = Barbero.objects.filter(activo=True)
    return render(request, 'clientes/reservar.html', {
        'servicios': servicios,
        'barberos': barberos
    })

@login_required
def cancelar_turno(request, turno_id):
    turno = get_object_or_404(Turno, id=turno_id, cliente=request.user.cliente)
    if turno.estado in ['pendiente', 'confirmado']:
        turno.estado = 'cancelado'
        turno.save()
        messages.success(request, 'Turno cancelado')
    return redirect('dashboard')

@login_required
def perfil(request):
    if request.method == 'POST':
        user = request.user
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.save()
        
        cliente = user.cliente
        cliente.telefono = request.POST.get('telefono')
        cliente.save()
        
        messages.success(request, 'Perfil actualizado')
        return redirect('perfil')
    
    return render(request, 'clientes/perfil.html')