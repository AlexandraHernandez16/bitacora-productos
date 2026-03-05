from .models import Bitacora
from django.contrib.auth import get_user_model

User = get_user_model()


def registrar_bitacora(usuario=None, accion='', tabla_afectada='', descripcion='', ip='0.0.0.0', resultado='fallo'):
    """
    Función auxiliar para registrar acciones en la bitácora
    
    Args:
        usuario: Objeto Usuario que realiza la acción
        accion: Tipo de acción (CREATE, READ, UPDATE, DELETE, LOGIN, LOGOUT)
        tabla_afectada: Nombre de la tabla afectada
        descripcion: Descripción de la acción realizada
        ip: Dirección IP del cliente
        resultado: Resultado de la acción (éxito o fallo)
    """
    try:
        Bitacora.objects.create(
            usuario=usuario,
            accion=accion,
            tabla_afectada=tabla_afectada,
            descripcion=descripcion,
            ip=ip,
            resultado=resultado
        )
    except Exception as e:
        print(f"Error al registrar en bitácora: {str(e)}")
