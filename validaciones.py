"""
Módulo de validaciones para el sistema de reservas
"""
import re
from datetime import datetime


def validar_fecha(fecha):
    """
    Valida que la fecha tenga el formato DD/MM/YYYY y sea una fecha válida
    
    Args:
        fecha (str): Fecha a validar
        
    Returns:
        bool: True si es válida, False si no
    """
    try:
        # Verificar formato con regex
        patron = r'^\d{2}/\d{2}/\d{4}$'
        if not re.match(patron, fecha):
            return False
        
        # Verificar que sea una fecha real
        dia, mes, año = map(int, fecha.split('/'))
        datetime(año, mes, dia)
        return True
    except ValueError:
        return False


def validar_correo(correo):
    """
    Valida que el correo tenga un formato básico válido
    
    Args:
        correo (str): Correo a validar
        
    Returns:
        bool: True si es válido, False si no
    """
    # Patrón básico: debe tener @ y al menos un punto después del @
    patron = r'^[^@]+@[^@]+\.[^@]+$'
    return bool(re.match(patron, correo))


def validar_opcion(entrada, opciones_validas):
    """
    Valida que la entrada sea una de las opciones válidas
    
    Args:
        entrada (str): Entrada del usuario
        opciones_validas (list): Lista de opciones válidas
        
    Returns:
        bool: True si es válida, False si no
    """
    return entrada in opciones_validas
