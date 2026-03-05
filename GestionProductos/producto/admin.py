from django.contrib import admin
from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """Administrador para el modelo Producto"""
    list_display = ['nombre', 'precio', 'stock', 'categoria', 'usuario_creador', 'fecha_creacion']
    list_filter = ['categoria', 'fecha_creacion', 'fecha_actualizacion']
    search_fields = ['nombre', 'categoria', 'descripcion']
    ordering = ['-fecha_creacion']
    readonly_fields = ['fecha_creacion', 'fecha_actualizacion']
