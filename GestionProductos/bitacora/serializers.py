from rest_framework import serializers
from .models import Bitacora


class BitacoraSerializer(serializers.ModelSerializer):
    """Serializer para el modelo Bitácora"""
    usuario_username = serializers.CharField(source='usuario.username', read_only=True)
    
    class Meta:
        model = Bitacora
        fields = ['id', 'usuario', 'usuario_username', 'accion', 'tabla_afectada', 
                  'descripcion', 'fecha', 'ip', 'resultado']
        read_only_fields = ['id', 'fecha']
