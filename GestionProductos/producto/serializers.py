from rest_framework import serializers
from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Producto"""
    usuario_creador_username = serializers.CharField(source='usuario_creador.username', read_only=True)
    
    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'precio', 'stock', 'categoria', 'descripcion', 
                  'usuario_creador', 'usuario_creador_username', 'fecha_creacion', 'fecha_actualizacion']
        read_only_fields = ['id', 'fecha_creacion', 'fecha_actualizacion', 'usuario_creador']
