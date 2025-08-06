import os
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.exceptions import AuthenticationFailed
from django.contrib.auth import authenticate
from rest_framework import serializers
from modulo_actas.models import Usuario
from .models import Acta, Compromiso, Gestion  

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = 'email'

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        try:
            user = Usuario.objects.get(email=email)
        except Usuario.DoesNotExist:
            raise AuthenticationFailed("Usuario no encontrado")

        user = authenticate(request=self.context.get('request'), username=email, password=password)

        if not user:
            raise AuthenticationFailed("Credenciales incorrectas")

        data = super().validate({
            self.username_field: email,
            'password': password
        })

        data['rol'] = user.rol
        data['username'] = user.username
        data['email'] = user.email

        return data


# Serializer para mostrar el archivo de la gestion
class GestionSerializer(serializers.ModelSerializer):
    archivo_url = serializers.SerializerMethodField()

    class Meta:
        model = Gestion
        fields = ['id', 'fecha', 'descripcion', 'archivo', 'archivo_url']

    def get_archivo_url(self, obj):
        request = self.context.get('request')
        if obj.archivo and hasattr(obj.archivo, 'url'):
            if request is not None:
                return request.build_absolute_uri(obj.archivo.url)
            return obj.archivo.url
        return None

# Compromiso con gestiones anidadas
class CompromisoSerializer(serializers.ModelSerializer):
    gestiones = GestionSerializer(many=True, read_only=True)

    class Meta:
        model = Compromiso
        fields = ['id', 'descripcion', 'responsable', 'gestiones']


class ActaSerializer(serializers.ModelSerializer):
    compromisos = CompromisoSerializer(many=True, read_only=True)
    creador = serializers.StringRelatedField()
    pdf = serializers.FileField(source='archivo_pdf', read_only=True)

    class Meta:
        model = Acta
        fields = ['id', 'titulo', 'estado', 'fecha', 'creador', 'compromisos', 'pdf']

class GestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Gestion
        fields = '__all__'

    def validate_archivo(self, archivo):
        ext_permitidas = ['.pdf', '.jpg', '.jpeg']
        ext = os.path.splitext(archivo.name)[1].lower()

        if ext not in ext_permitidas:
            raise serializers.ValidationError('Solo se permiten archivos PDF o JPG.')

        if archivo.size > 5 * 1024 * 1024:  # 5 MB
            raise serializers.ValidationError('El archivo no debe superar los 5MB.')

        return archivo
