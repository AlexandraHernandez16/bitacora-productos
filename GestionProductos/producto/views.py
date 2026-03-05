from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Producto
from .serializers import ProductoSerializer
from bitacora.utils import registrar_bitacora


def obtener_ip_cliente(request):
    """Obtener la dirección IP del cliente"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


class ProductoViewSet(viewsets.ModelViewSet):
    """ViewSet para gestionar productos"""
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        """Crear un nuevo producto"""
        ip_cliente = obtener_ip_cliente(request)
        
        try:
            response = super().create(request, *args, **kwargs)
            
            # Registrar en la bitácora
            registrar_bitacora(
                usuario=request.user,
                accion='CREATE',
                tabla_afectada='producto_producto',
                descripcion=f'Producto "{request.data.get("nombre")}" creado',
                ip=ip_cliente,
                resultado='éxito'
            )
            
            return response
        except Exception as e:
            registrar_bitacora(
                usuario=request.user,
                accion='CREATE',
                tabla_afectada='producto_producto',
                descripcion=f'Error al crear producto: {str(e)}',
                ip=ip_cliente,
                resultado='fallo'
            )
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def update(self, request, *args, **kwargs):
        """Actualizar un producto"""
        ip_cliente = obtener_ip_cliente(request)
        producto_id = kwargs.get('pk')
        
        try:
            response = super().update(request, *args, **kwargs)
            
            registrar_bitacora(
                usuario=request.user,
                accion='UPDATE',
                tabla_afectada='producto_producto',
                descripcion=f'Producto ID {producto_id} actualizado',
                ip=ip_cliente,
                resultado='éxito'
            )
            
            return response
        except Exception as e:
            registrar_bitacora(
                usuario=request.user,
                accion='UPDATE',
                tabla_afectada='producto_producto',
                descripcion=f'Error al actualizar producto ID {producto_id}: {str(e)}',
                ip=ip_cliente,
                resultado='fallo'
            )
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        """Eliminar un producto"""
        ip_cliente = obtener_ip_cliente(request)
        producto_id = kwargs.get('pk')
        
        try:
            response = super().destroy(request, *args, **kwargs)
            
            registrar_bitacora(
                usuario=request.user,
                accion='DELETE',
                tabla_afectada='producto_producto',
                descripcion=f'Producto ID {producto_id} eliminado',
                ip=ip_cliente,
                resultado='éxito'
            )
            
            return response
        except Exception as e:
            registrar_bitacora(
                usuario=request.user,
                accion='DELETE',
                tabla_afectada='producto_producto',
                descripcion=f'Error al eliminar producto ID {producto_id}: {str(e)}',
                ip=ip_cliente,
                resultado='fallo'
            )
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
