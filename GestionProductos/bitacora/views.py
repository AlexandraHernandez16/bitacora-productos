from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from .models import Bitacora
from .serializers import BitacoraSerializer


class BitacoraViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet para ver la bitácora de acciones"""
    queryset = Bitacora.objects.all()
    serializer_class = BitacoraSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['descripcion', 'tabla_afectada', 'usuario__username']
    ordering_fields = ['fecha', 'accion']
    ordering = ['-fecha']
