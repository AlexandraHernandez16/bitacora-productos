from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_http_methods
from bitacora.utils import registrar_bitacora
import socket

from .serializers import (
    UsuarioSerializer,
    UsuarioRegistroSerializer,
    TokenObtainPairCustomSerializer
)

User = get_user_model()


def obtener_ip_cliente(request):
    """Obtener la dirección IP del cliente"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


class LoginTokenView(TokenObtainPairView):
    """Vista personalizada para el login con JWT"""
    serializer_class = TokenObtainPairCustomSerializer
    
    def post(self, request, *args, **kwargs):
        """Manejar la solicitud de login"""
        ip_cliente = obtener_ip_cliente(request)
        
        try:
            response = super().post(request, *args, **kwargs)
            
            # Registrar el login en la bitácora
            usuario = User.objects.get(username=request.data.get('username'))
            registrar_bitacora(
                usuario=usuario,
                accion='LOGIN',
                tabla_afectada='auth',
                descripcion=f'Usuario {usuario.username} inició sesión',
                ip=ip_cliente,
                resultado='éxito'
            )
            
            return response
        except Exception as e:
            # Registrar el intento fallido en la bitácora
            username = request.data.get('username', 'desconocido')
            registrar_bitacora(
                usuario=None,
                accion='LOGIN',
                tabla_afectada='auth',
                descripcion=f'Intento de login fallido para el usuario {username}',
                ip=ip_cliente,
                resultado='fallo'
            )
            
            return Response(
                {'error': 'Credenciales inválidas'},
                status=status.HTTP_401_UNAUTHORIZED
            )


class UsuarioViewSet(viewsets.ModelViewSet):
    """ViewSet para gestionar usuarios"""
    queryset = User.objects.all()
    serializer_class = UsuarioSerializer
    
    def get_permissions(self):
        """Definir permisos según la acción"""
        if self.action == 'create':
            permission_classes = [AllowAny]
        elif self.action in ['list', 'retrieve', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAuthenticated]
        
        return [permission() for permission in permission_classes]
    
    def get_serializer_class(self):
        """Usar diferentes serializers según la acción"""
        if self.action == 'create':
            return UsuarioRegistroSerializer
        return UsuarioSerializer
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def perfil(self, request):
        """Obtener el perfil del usuario actual"""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
    
    def create(self, request, *args, **kwargs):
        """Crear un nuevo usuario (registro)"""
        ip_cliente = obtener_ip_cliente(request)
        
        try:
            response = super().create(request, *args, **kwargs)
            usuario = User.objects.get(username=request.data.get('username'))
            
            # Registrar el registro en la bitácora
            registrar_bitacora(
                usuario=usuario,
                accion='CREATE',
                tabla_afectada='usuarios_usuario',
                descripcion=f'Nuevo usuario {usuario.username} registrado',
                ip=ip_cliente,
                resultado='éxito'
            )
            
            return response
        except Exception as e:
            # Registrar el registro fallido
            registrar_bitacora(
                usuario=None,
                accion='CREATE',
                tabla_afectada='usuarios_usuario',
                descripcion=f'Intento de registro fallido: {str(e)}',
                ip=ip_cliente,
                resultado='fallo'
            )
            
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
