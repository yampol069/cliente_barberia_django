from django.contrib import admin
from .models import Cliente, Barbero, Servicio, Turno, Calificacion

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['user', 'telefono', 'visitas_totales', 'es_premium']
    search_fields = ['user__username', 'user__first_name', 'user__last_name']

@admin.register(Barbero)
class BarberoAdmin(admin.ModelAdmin):
    list_display = ['nombre_completo', 'especialidad', 'activo', 'rating']
    search_fields = ['nombre', 'apellido']

@admin.register(Servicio)
class ServicioAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'duracion_minutos', 'activo']
    search_fields = ['nombre']

@admin.register(Turno)
class TurnoAdmin(admin.ModelAdmin):
    list_display = ['cliente', 'servicio', 'barbero', 'fecha', 'hora', 'estado']
    list_filter = ['estado', 'fecha', 'barbero']
    search_fields = ['cliente__user__username']

@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ['turno', 'puntuacion', 'fecha']