"""
Módulo de utilidades para el sistema de reservas
"""
import random
import string
import os


# Constantes del sistema
BLOQUES_HORARIOS = [
    "09:00", "10:00", "11:00", "12:00",
    "13:00", "14:00", "15:00", "16:00",
    "17:00", "18:00", "19:00", "20:00"
]

HORA_APERTURA = 9
HORA_CIERRE = 21


def generar_id(reservas):
    """
    Genera un ID único alfanumérico para una reserva
    
    Args:
        reservas (dict): Diccionario de todas las reservas para verificar unicidad
        
    Returns:
        str: ID único de 8 caracteres
    """
    while True:
        # Generar ID de 8 caracteres (letras mayúsculas y números)
        caracteres = string.ascii_uppercase + string.digits
        nuevo_id = ''.join(random.choice(caracteres) for _ in range(8))
        
        # Verificar que sea único
        if not buscar_reserva_por_id(nuevo_id, reservas):
            return nuevo_id


def buscar_reserva_por_id(id_reserva, reservas):
    """
    Busca una reserva por su ID en todo el sistema
    
    Args:
        id_reserva (str): ID de la reserva a buscar
        reservas (dict): Diccionario de todas las reservas
        
    Returns:
        dict o None: Información de la reserva si se encuentra, None si no
    """
    for fecha, bloques in reservas.items():
        for hora, datos in bloques.items():
            if datos['id'] == id_reserva:
                return datos
    return None


def obtener_bloques_horarios():
    """
    Retorna la lista de todos los bloques horarios disponibles
    
    Returns:
        list: Lista de strings con las horas en formato HH:00
    """
    return BLOQUES_HORARIOS.copy()


def mostrar_disclaimer():
    """
    Muestra el disclaimer con la información importante del restaurante
    """
    print("\n" + "=" * 50)
    print("          INFORMACIÓN IMPORTANTE")
    print("=" * 50)
    print("• Todos los bloques son de 1 hora completa")
    print("• Solo tiene 1 hora para su reservación")
    print("• Horario del restaurante: 9:00 AM - 9:00 PM")
    print("=" * 50 + "\n")


def limpiar_pantalla():
    """
    Limpia la pantalla de la terminal
    """
    os.system('clear' if os.name != 'nt' else 'cls')


def formatear_hora_rango(hora):
    """
    Convierte una hora en formato HH:00 a un rango HH:00 - HH+1:00
    
    Args:
        hora (str): Hora en formato HH:00
        
    Returns:
        str: Rango de hora formateado
    """
    hora_int = int(hora.split(':')[0])
    hora_siguiente = hora_int + 1
    return f"{hora} - {hora_siguiente:02d}:00"


def pausar():
    """
    Pausa la ejecución hasta que el usuario presione Enter
    """
    input("\nPresione Enter para continuar...")
