from django.db import models
from django.contrib.auth.models import AbstractUser

# Modelo personalizado de usuario
class Usuario(AbstractUser):
    ROL_CHOICES = (
        ('ADMIN', 'Administrador'),
        ('BASE', 'Usuario Base'),
    )
    
    rol = models.CharField(max_length=10, choices=ROL_CHOICES, default='BASE')
    email = models.EmailField(unique=True) 

    USERNAME_FIELD = 'email'  
    REQUIRED_FIELDS = ['username'] 

    def __str__(self):
        return f'{self.username} ({self.rol})'


# Modelo de las actas
class Acta(models.Model):
    titulo = models.CharField(max_length=255)
    estado = models.CharField(max_length=100) 
    fecha = models.DateField()

    archivo_pdf = models.FileField(upload_to='gestiones/', null=True, blank=True)

    creador = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='actas_creadas'
    )

    def __str__(self):
        return self.titulo



# Modelo de compromisos que están dentro de un acta
class Compromiso(models.Model):
    acta = models.ForeignKey(
        Acta,
        on_delete=models.CASCADE,
        related_name='compromisos'
    )
    descripcion = models.TextField()
    
    responsable = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='compromisos_asignados'
    )

    def __str__(self):
        return f'Compromiso en "{self.acta.titulo}"'


# Modelo de gestiones asociadas a compromisos
class Gestion(models.Model):
    compromiso = models.ForeignKey(
        Compromiso,
        on_delete=models.CASCADE,
        related_name='gestiones'
    )
    fecha = models.DateField()
    descripcion = models.TextField()

    archivo = models.FileField(upload_to='gestiones/', null=True, blank=True)

    def __str__(self):
        return f'Gestión del {self.fecha} para {self.compromiso}'
