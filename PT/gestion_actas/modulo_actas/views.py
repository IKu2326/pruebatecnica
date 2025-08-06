from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import (
    CustomTokenObtainPairSerializer,
    ActaSerializer,
    GestionSerializer
)
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser
from django.db.models import Q
from rest_framework import status

from .models import Acta, Gestion, Compromiso

# --------------------------
# AUTENTICACIÓN PERSONALIZADA
# --------------------------
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

# --------------------------
# LISTADO DE ACTAS
# --------------------------
class ActasView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        usuario = request.user
        actas = Acta.objects.all()

        if usuario.rol == 'BASE':
            actas = actas.filter(
                Q(creador=usuario) |
                Q(compromisos__responsable=usuario)
            ).distinct()

        # Filtros
        estado = request.GET.get('estado')
        titulo = request.GET.get('titulo')
        fecha = request.GET.get('fecha')

        if estado:
            actas = actas.filter(estado__icontains=estado)
        if titulo:
            actas = actas.filter(titulo__icontains=titulo)
        if fecha:
            actas = actas.filter(fecha=fecha)

        serializer = ActaSerializer(actas, many=True)
        return Response(serializer.data)

# --------------------------
# DETALLE DE ACTA
# --------------------------
class ActaDetalleView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, id):
        try:
            acta = Acta.objects.get(pk=id)

            if request.user.rol == 'BASE':
                es_creador = acta.creador == request.user
                es_responsable = acta.compromisos.filter(responsable=request.user).exists()
                if not (es_creador or es_responsable):
                    return Response({'detail': 'No tienes permiso para ver esta acta'}, status=403)

            serializer = ActaSerializer(acta)
            return Response(serializer.data)

        except Acta.DoesNotExist:
            return Response({'detail': 'Acta no encontrada'}, status=404)

# --------------------------
# CREAR GESTIÓN
# --------------------------
class CrearGestionView(APIView):
    permission_classes = [IsAuthenticated]
    parser_classes = [MultiPartParser, FormParser]

    def post(self, request):
        archivo = request.FILES.get('archivo')
        if archivo:
            # Validación de tipo
            ext = archivo.name.split('.')[-1].lower()
            if ext not in ['pdf', 'jpg']:
                return Response({'error': 'Solo se permiten archivos .pdf o .jpg'}, status=400)

            # Validación de tamaño
            if archivo.size > 5 * 1024 * 1024:
                return Response({'error': 'El archivo no puede superar los 5MB'}, status=400)

        serializer = GestionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)
