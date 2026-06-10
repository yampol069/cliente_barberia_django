from rest_framework import serializers, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Servicio, Barbero, Turno, Cliente

# Serializers (convierten modelos a JSON)
class ServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servicio
        fields = ['id', 'nombre', 'descripcion', 'precio', 'duracion_minutos']

class BarberoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Barbero
        fields = ['id', 'nombre_completo', 'especialidad', 'rating']

class TurnoSerializer(serializers.ModelSerializer):
    servicio_nombre = serializers.CharField(source='servicio.nombre', read_only=True)
    barbero_nombre = serializers.CharField(source='barbero.nombre_completo', read_only=True)
    
    class Meta:
        model = Turno
        fields = ['id', 'servicio', 'servicio_nombre', 'barbero', 'barbero_nombre', 
                  'fecha', 'hora', 'estado']

# APIs
@api_view(['GET'])
def listar_servicios(request):
    servicios = Servicio.objects.filter(activo=True)
    serializer = ServicioSerializer(servicios, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def listar_barberos(request):
    barberos = Barbero.objects.filter(activo=True)
    serializer = BarberoSerializer(barberos, many=True)
    return Response(serializer.data)

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def mis_turnos(request):
    if request.method == 'GET':
        turnos = Turno.objects.filter(cliente=request.user.cliente)
        serializer = TurnoSerializer(turnos, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        # Crear nuevo turno
        serializer = TurnoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(cliente=request.user.cliente)
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def reservar_turno_api(request):
    servicio_id = request.data.get('servicio_id')
    barbero_id = request.data.get('barbero_id')
    fecha = request.data.get('fecha')
    hora = request.data.get('hora')
    
    turno = Turno.objects.create(
        cliente=request.user.cliente,
        servicio_id=servicio_id,
        barbero_id=barbero_id,
        fecha=fecha,
        hora=hora,
        estado='pendiente'
    )
    
    serializer = TurnoSerializer(turno)
    return Response(serializer.data, status=201)