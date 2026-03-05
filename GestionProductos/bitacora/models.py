from django.db import models
from django.contrib.auth import get_user_model


class Bitacora(models.Model):
    """Modelo para registrar todas las acciones realizadas por los usuarios"""
    
    ACCIONES = [
        ('CREATE', 'Crear'),
        ('READ', 'Leer'),
        ('UPDATE', 'Actualizar'),
        ('DELETE', 'Eliminar'),
        ('LOGIN', 'Iniciar Sesión'),
        ('LOGOUT', 'Cerrar Sesión'),
    ]
    
    RESULTADOS = [
        ('éxito', 'Éxito'),
        ('fallo', 'Fallo'),
    ]
    
    id = models.AutoField(primary_key=True, verbose_name="ID")
    usuario = models.ForeignKey(get_user_model(), on_delete=models.PROTECT, verbose_name="Usuario", null=True, blank=True)
    accion = models.CharField(max_length=20, choices=ACCIONES, verbose_name="Acción")
    tabla_afectada = models.CharField(max_length=100, verbose_name="Tabla Afectada")
    descripcion = models.TextField(verbose_name="Descripción")
    fecha = models.DateTimeField(auto_now_add=True, verbose_name="Fecha")
    ip = models.GenericIPAddressField(verbose_name="Dirección IP")
    resultado = models.CharField(max_length=10, choices=RESULTADOS, default='fallo', verbose_name="Resultado")
    
    class Meta:
        verbose_name = "Bitácora"
        verbose_name_plural = "Bitácoras"
        ordering = ['-fecha']
        db_table = 'bitacora_bitacora'
    
    def __str__(self):
        username = self.usuario.username if self.usuario else "Anónimo"
        return f"{self.accion} - {username} - {self.fecha}"
