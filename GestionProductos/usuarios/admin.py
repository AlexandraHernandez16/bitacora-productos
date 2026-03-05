from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    """Administrador personalizado para el modelo Usuario"""
    list_display = ['username', 'email', 'first_name', 'last_name', 'activo', 'fecha_creacion']
    list_filter = ['activo', 'fecha_creacion']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    ordering = ['-fecha_creacion']
