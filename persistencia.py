"""
Módulo de persistencia para el sistema de reservas
Maneja el guardado, carga y backup de las reservas en archivos JSON
"""
import json
import os
from datetime import datetime
import shutil


# Constantes de configuración
ARCHIVO_RESERVAS = "reservas.json"
CARPETA_BACKUP = "backup"
MAX_BACKUPS = 5


def inicializar_archivos():
    """
    Inicializa los archivos y carpetas necesarios para el sistema
    Crea el archivo de reservas vacío y la carpeta de backups si no existen
    """
    # Crear carpeta de backups si no existe
    if not os.path.exists(CARPETA_BACKUP):
        os.makedirs(CARPETA_BACKUP)
        print(f"✓ Carpeta '{CARPETA_BACKUP}' creada")
    
    # Crear archivo de reservas vacío si no existe
    if not os.path.exists(ARCHIVO_RESERVAS):
        with open(ARCHIVO_RESERVAS, 'w', encoding='utf-8') as archivo:
            json.dump({}, archivo, indent=2, ensure_ascii=False)
        print(f"✓ Archivo '{ARCHIVO_RESERVAS}' creado")


def cargar_reservas():
    """
    Carga las reservas desde el archivo JSON
    
    Returns:
        dict: Diccionario con todas las reservas, o {} si no hay archivo o está corrupto
    """
    inicializar_archivos()
    
    try:
        with open(ARCHIVO_RESERVAS, 'r', encoding='utf-8') as archivo:
            reservas = json.load(archivo)
            print(f"✓ Reservas cargadas exitosamente")
            return reservas
    except json.JSONDecodeError:
        print("⚠️  Archivo JSON corrupto, intentando cargar backup...")
        return cargar_backup_mas_reciente()
    except FileNotFoundError:
        print("⚠️  No se encontró archivo de reservas, iniciando con datos vacíos")
        return {}
    except Exception as e:
        print(f"❌ Error al cargar reservas: {e}")
        return {}


def cargar_backup_mas_reciente():
    """
    Carga el backup más reciente disponible
    
    Returns:
        dict: Diccionario con las reservas del backup, o {} si no hay backups
    """
    try:
        # Listar todos los backups
        backups = [f for f in os.listdir(CARPETA_BACKUP) if f.endswith('.json')]
        
        if not backups:
            print("⚠️  No hay backups disponibles, iniciando con datos vacíos")
            return {}
        
        # Ordenar por fecha (más reciente primero)
        backups.sort(reverse=True)
        backup_reciente = os.path.join(CARPETA_BACKUP, backups[0])
        
        with open(backup_reciente, 'r', encoding='utf-8') as archivo:
            reservas = json.load(archivo)
            print(f"✓ Backup cargado exitosamente: {backups[0]}")
            return reservas
    except Exception as e:
        print(f"❌ Error al cargar backup: {e}")
        return {}


def guardar_reservas(reservas):
    """
    Guarda las reservas en el archivo JSON
    Crea un backup automático antes de guardar
    
    Args:
        reservas (dict): Diccionario con todas las reservas
        
    Returns:
        bool: True si se guardó exitosamente, False si hubo error
    """
    try:
        # Crear backup antes de guardar
        crear_backup(reservas)
        
        # Guardar reservas
        with open(ARCHIVO_RESERVAS, 'w', encoding='utf-8') as archivo:
            json.dump(reservas, archivo, indent=2, ensure_ascii=False)
        
        # Limpiar backups antiguos
        limpiar_backups_antiguos()
        
        return True
    except Exception as e:
        print(f"❌ Error al guardar reservas: {e}")
        return False


def crear_backup(reservas):
    """
    Crea una copia de respaldo de las reservas actuales
    
    Args:
        reservas (dict): Diccionario con todas las reservas
        
    Returns:
        bool: True si se creó exitosamente, False si hubo error
    """
    try:
        # Crear carpeta de backups si no existe
        if not os.path.exists(CARPETA_BACKUP):
            os.makedirs(CARPETA_BACKUP)
        
        # Generar nombre con timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_backup = f"reservas_backup_{timestamp}.json"
        ruta_backup = os.path.join(CARPETA_BACKUP, nombre_backup)
        
        # Guardar backup
        with open(ruta_backup, 'w', encoding='utf-8') as archivo:
            json.dump(reservas, archivo, indent=2, ensure_ascii=False)
        
        return True
    except Exception as e:
        print(f"⚠️  Error al crear backup: {e}")
        return False


def limpiar_backups_antiguos():
    """
    Mantiene solo los últimos MAX_BACKUPS backups, elimina los más antiguos
    """
    try:
        # Listar todos los backups
        backups = [f for f in os.listdir(CARPETA_BACKUP) if f.endswith('.json')]
        
        # Si hay más de MAX_BACKUPS, eliminar los más antiguos
        if len(backups) > MAX_BACKUPS:
            backups.sort()  # Ordenar por nombre (timestamp)
            backups_a_eliminar = backups[:-MAX_BACKUPS]
            
            for backup in backups_a_eliminar:
                ruta_backup = os.path.join(CARPETA_BACKUP, backup)
                os.remove(ruta_backup)
    except Exception as e:
        print(f"⚠️  Error al limpiar backups: {e}")


def obtener_info_backups():
    """
    Obtiene información sobre los backups disponibles
    
    Returns:
        list: Lista de diccionarios con información de cada backup
    """
    try:
        backups = [f for f in os.listdir(CARPETA_BACKUP) if f.endswith('.json')]
        backups.sort(reverse=True)
        
        info_backups = []
        for backup in backups:
            ruta_backup = os.path.join(CARPETA_BACKUP, backup)
            tamaño = os.path.getsize(ruta_backup)
            
            # Extraer fecha del nombre
            try:
                fecha_str = backup.replace('reservas_backup_', '').replace('.json', '')
                fecha = datetime.strptime(fecha_str, "%Y%m%d_%H%M%S")
                fecha_formateada = fecha.strftime("%d/%m/%Y %H:%M:%S")
            except:
                fecha_formateada = "Fecha desconocida"
            
            info_backups.append({
                'nombre': backup,
                'fecha': fecha_formateada,
                'tamaño': f"{tamaño} bytes"
            })
        
        return info_backups
    except Exception as e:
        print(f"❌ Error al obtener información de backups: {e}")
        return []
