# datos_iniciales.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'barberia_project.settings')
django.setup()

from clientes.models import Barbero, Servicio

# Crear barberos
barberos = [
    {'nombre': 'Carlos', 'apellido': 'Rodríguez', 'especialidad': 'Especialista en Cortes Clásicos', 'experiencia_anios': 8, 'rating': 4.8},
    {'nombre': 'Miguel', 'apellido': 'Sánchez', 'especialidad': 'Especialista en Cortes Modernos', 'experiencia_anios': 6, 'rating': 4.9},
    {'nombre': 'Andrés', 'apellido': 'López', 'especialidad': 'Especialista en Afeitado', 'experiencia_anios': 5, 'rating': 4.7},
]

for b in barberos:
    Barbero.objects.get_or_create(
        nombre=b['nombre'],
        apellido=b['apellido'],
        defaults={
            'especialidad': b['especialidad'],
            'experiencia_anios': b['experiencia_anios'],
            'rating': b['rating'],
            'activo': True
        }
    )

# Crear servicios
servicios = [
    {'nombre': 'Corte Clásico', 'descripcion': 'Tijera y máquina. Estilos atemporales con acabado de navaja.', 'precio': 12000, 'duracion_minutos': 45},
    {'nombre': 'Barba & Afeitado', 'descripcion': 'Tratamiento completo con toallas calientes y aceites esenciales.', 'precio': 9000, 'duracion_minutos': 30},
    {'nombre': 'Degradado Fade', 'descripcion': 'El fade perfecto, con transiciones suaves y estilo urbano.', 'precio': 14000, 'duracion_minutos': 50},
    {'nombre': 'Combo Rey', 'descripcion': 'Corte + Barba + Mascarilla + Cerveza artesanal.', 'precio': 22000, 'duracion_minutos': 90},
]

for s in servicios:
    Servicio.objects.get_or_create(
        nombre=s['nombre'],
        defaults={
            'descripcion': s['descripcion'],
            'precio': s['precio'],
            'duracion_minutos': s['duracion_minutos'],
            'activo': True
        }
    )

print("Datos iniciales creados exitosamente!")