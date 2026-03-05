from django.contrib import admin
from .models import Bitacora


@admin.register(Bitacora)
class BitacoraAdmin(admin.ModelAdmin):
    """Administrador para el modelo Bitácora"""
    list_display = ['usuario', 'accion', 'tabla_afectada', 'fecha', 'ip', 'resultado']
    list_filter = ['accion', 'tabla_afectada', 'resultado', 'fecha']
    search_fields = ['usuario__username', 'descripcion', 'tabla_afectada', 'ip']
    ordering = ['-fecha']
    readonly_fields = ['fecha']
