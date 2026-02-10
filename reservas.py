"""
Módulo de gestión de reservas
"""
from validaciones import validar_fecha, validar_correo
from utilidades import (
    generar_id, buscar_reserva_por_id, obtener_bloques_horarios,
    mostrar_disclaimer, formatear_hora_rango, pausar
)


def mostrar_disponibilidad(fecha, reservas):
    """
    Muestra la tabla de disponibilidad para una fecha específica
    
    Args:
        fecha (str): Fecha en formato DD/MM/YYYY
        reservas (dict): Diccionario de todas las reservas
    """
    print(f"\nDisponibilidad para {fecha}:")
    print("-" * 40)
    
    bloques = obtener_bloques_horarios()
    reservas_fecha = reservas.get(fecha, {})
    
    for hora in bloques:
        rango = formatear_hora_rango(hora)
        if hora in reservas_fecha:
            print(f"{rango}  [OCUPADO]    ❌")
        else:
            print(f"{rango}  [DISPONIBLE] ✓")
    
    print("-" * 40)


def listar_horas_disponibles(fecha, reservas):
    """
    Lista solo las horas disponibles de una fecha con números para selección
    
    Args:
        fecha (str): Fecha en formato DD/MM/YYYY
        reservas (dict): Diccionario de todas las reservas
        
    Returns:
        list: Lista de horas disponibles
    """
    bloques = obtener_bloques_horarios()
    reservas_fecha = reservas.get(fecha, {})
    
    disponibles = []
    for hora in bloques:
        if hora not in reservas_fecha:
            disponibles.append(hora)
    
    return disponibles


def checar_reservas(reservas):
    """
    Opción 1: Permite consultar las reservas de un día específico
    
    Args:
        reservas (dict): Diccionario de todas las reservas
    """
    print("\n" + "=" * 50)
    print("           CHECAR RESERVAS")
    print("=" * 50)
    
    mostrar_disclaimer()
    
    while True:
        fecha = input("Ingrese la fecha (DD/MM/YYYY): ").strip()
        
        if not validar_fecha(fecha):
            print("❌ Fecha inválida. Use el formato DD/MM/YYYY")
            continue
        
        # Mostrar disponibilidad
        mostrar_disponibilidad(fecha, reservas)
        
        # Mostrar opciones
        print("\n¿Qué desea hacer?")
        print("1. Hacer una reserva")
        print("2. Volver al menú principal")
        
        opcion = input("\nSeleccione una opción (1-2): ").strip()
        
        if opcion == "1":
            # Ir al flujo de hacer reserva con la fecha ya consultada
            hacer_reserva(reservas, fecha_inicial=fecha)
            break
        elif opcion == "2":
            break
        else:
            print("❌ Opción inválida")


def hacer_reserva(reservas, fecha_inicial=None):
    """
    Opción 2: Proceso completo para crear una nueva reserva
    
    Args:
        reservas (dict): Diccionario de todas las reservas
        fecha_inicial (str): Fecha precargada (opcional)
    """
    print("\n" + "=" * 50)
    print("           HACER UNA RESERVA")
    print("=" * 50)
    
    mostrar_disclaimer()
    
    # Solicitar datos personales
    print("Por favor, ingrese sus datos:")
    nombre = input("Nombre completo: ").strip()
    
    while not nombre:
        print("❌ El nombre no puede estar vacío")
        nombre = input("Nombre completo: ").strip()
    
    telefono = input("Número de teléfono: ").strip()
    
    while not telefono:
        print("❌ El teléfono no puede estar vacío")
        telefono = input("Número de teléfono: ").strip()
    
    correo = input("Correo electrónico: ").strip()
    
    while not validar_correo(correo):
        print("❌ Correo inválido. Debe contener @ y un dominio válido")
        correo = input("Correo electrónico: ").strip()
    
    # Loop de selección de fecha y hora
    fecha_seleccionada = fecha_inicial
    hora_seleccionada = None
    
    while not hora_seleccionada:
        # Solicitar fecha si no hay una precargada
        if not fecha_seleccionada:
            fecha = input("\nIngrese la fecha (DD/MM/YYYY): ").strip()
            
            if not validar_fecha(fecha):
                print("❌ Fecha inválida. Use el formato DD/MM/YYYY")
                continue
            
            fecha_seleccionada = fecha
        
        # Mostrar disponibilidad
        mostrar_disponibilidad(fecha_seleccionada, reservas)
        
        # Listar horas disponibles
        horas_disponibles = listar_horas_disponibles(fecha_seleccionada, reservas)
        
        if not horas_disponibles:
            print("\n❌ No hay horarios disponibles para esta fecha")
            print("\nOpciones:")
            print("1. Revisar otro día")
            print("2. Volver al menú principal")
            
            opcion = input("\nSeleccione una opción (1-2): ").strip()
            
            if opcion == "1":
                fecha_seleccionada = None
                continue
            else:
                return
        
        # Mostrar opciones de hora
        print("\nHoras disponibles:")
        for i, hora in enumerate(horas_disponibles, 1):
            rango = formatear_hora_rango(hora)
            print(f"{i}. {rango}")
        
        print(f"{len(horas_disponibles) + 1}. Revisar otro día")
        
        # Solicitar selección
        try:
            seleccion = int(input("\nSeleccione una opción: ").strip())
            
            if seleccion == len(horas_disponibles) + 1:
                fecha_seleccionada = None
                continue
            elif 1 <= seleccion <= len(horas_disponibles):
                hora_seleccionada = horas_disponibles[seleccion - 1]
            else:
                print("❌ Opción inválida")
        except ValueError:
            print("❌ Debe ingresar un número")
    
    # Generar ID y crear reserva
    id_reserva = generar_id(reservas)
    
    # Crear estructura de fecha si no existe
    if fecha_seleccionada not in reservas:
        reservas[fecha_seleccionada] = {}
    
    # Guardar reserva
    reservas[fecha_seleccionada][hora_seleccionada] = {
        'id': id_reserva,
        'nombre': nombre,
        'telefono': telefono,
        'correo': correo,
        'fecha': fecha_seleccionada,
        'hora': hora_seleccionada
    }
    
    # Mostrar confirmación
    print("\n" + "╔" + "=" * 48 + "╗")
    print("║" + "      ¡RESERVA CONFIRMADA!".center(48) + "║")
    print("╚" + "=" * 48 + "╝")
    print(f"\nSu ID de reservación es: {id_reserva}")
    print("\n⚠️  IMPORTANTE: Guarde este ID para")
    print("   cancelar o modificar su reserva")
    print(f"\nFecha: {fecha_seleccionada}")
    print(f"Hora: {formatear_hora_rango(hora_seleccionada)}")
    print(f"Nombre: {nombre}")
    
    pausar()


def modificar_reservacion(reservas):
    """
    Opción 3: Permite modificar una reservación existente (fecha u hora) usando el ID
    
    Args:
        reservas (dict): Diccionario de todas las reservas
    """
    print("\n" + "=" * 50)
    print("           MODIFICAR RESERVACIÓN")
    print("=" * 50)
    
    while True:
        id_reserva = input("\nIngrese su ID de reservación: ").strip().upper()
        
        # Buscar reserva
        reserva = buscar_reserva_por_id(id_reserva, reservas)
        
        if not reserva:
            print("\n❌ ID no encontrado")
            print("\nOpciones:")
            print("1. Reintentar")
            print("2. Volver al menú principal")
            
            opcion = input("\nSeleccione una opción (1-2): ").strip()
            
            if opcion == "1":
                continue
            else:
                return
        
        # Mostrar información de la reserva actual
        print("\n" + "━" * 50)
        print("Reserva encontrada:")
        print("━" * 50)
        print(f"Nombre: {reserva['nombre']}")
        print(f"Fecha actual: {reserva['fecha']}")
        print(f"Hora actual: {formatear_hora_rango(reserva['hora'])}")
        print("━" * 50)
        
        # Guardar datos actuales
        fecha_anterior = reserva['fecha']
        hora_anterior = reserva['hora']
        
        # Menú de modificación
        print("\n¿Qué desea modificar?")
        print("1. Cambiar fecha")
        print("2. Cambiar hora (mismo día)")
        print("3. Cambiar fecha y hora")
        print("4. Cancelar modificación")
        
        opcion_mod = input("\nSeleccione una opción (1-4): ").strip()
        
        if opcion_mod == "4":
            print("\nModificación cancelada")
            pausar()
            return
        
        nueva_fecha = fecha_anterior
        nueva_hora = None
        
        # Opción 1: Cambiar fecha
        if opcion_mod == "1":
            while True:
                fecha = input("\nIngrese la nueva fecha (DD/MM/YYYY): ").strip()
                
                if not validar_fecha(fecha):
                    print("❌ Fecha inválida. Use el formato DD/MM/YYYY")
                    continue
                
                nueva_fecha = fecha
                break
            
            # Mostrar disponibilidad y seleccionar hora
            mostrar_disponibilidad(nueva_fecha, reservas)
            horas_disponibles = listar_horas_disponibles(nueva_fecha, reservas)
            
            if not horas_disponibles:
                print("\n❌ No hay horarios disponibles para esta fecha")
                print("Modificación cancelada")
                pausar()
                return
            
            print("\nHoras disponibles:")
            for i, hora in enumerate(horas_disponibles, 1):
                rango = formatear_hora_rango(hora)
                print(f"{i}. {rango}")
            
            try:
                seleccion = int(input("\nSeleccione nueva hora: ").strip())
                if 1 <= seleccion <= len(horas_disponibles):
                    nueva_hora = horas_disponibles[seleccion - 1]
                else:
                    print("❌ Opción inválida. Modificación cancelada")
                    pausar()
                    return
            except ValueError:
                print("❌ Debe ingresar un número. Modificación cancelada")
                pausar()
                return
        
        # Opción 2: Cambiar hora (mismo día)
        elif opcion_mod == "2":
            mostrar_disponibilidad(nueva_fecha, reservas)
            horas_disponibles = listar_horas_disponibles(nueva_fecha, reservas)
            
            if not horas_disponibles:
                print("\n❌ No hay horarios disponibles para esta fecha")
                print("Modificación cancelada")
                pausar()
                return
            
            print("\nHoras disponibles:")
            for i, hora in enumerate(horas_disponibles, 1):
                rango = formatear_hora_rango(hora)
                print(f"{i}. {rango}")
            
            try:
                seleccion = int(input("\nSeleccione nueva hora: ").strip())
                if 1 <= seleccion <= len(horas_disponibles):
                    nueva_hora = horas_disponibles[seleccion - 1]
                else:
                    print("❌ Opción inválida. Modificación cancelada")
                    pausar()
                    return
            except ValueError:
                print("❌ Debe ingresar un número. Modificación cancelada")
                pausar()
                return
        
        # Opción 3: Cambiar fecha y hora
        elif opcion_mod == "3":
            while True:
                fecha = input("\nIngrese la nueva fecha (DD/MM/YYYY): ").strip()
                
                if not validar_fecha(fecha):
                    print("❌ Fecha inválida. Use el formato DD/MM/YYYY")
                    continue
                
                nueva_fecha = fecha
                break
            
            # Mostrar disponibilidad y seleccionar hora
            mostrar_disponibilidad(nueva_fecha, reservas)
            horas_disponibles = listar_horas_disponibles(nueva_fecha, reservas)
            
            if not horas_disponibles:
                print("\n❌ No hay horarios disponibles para esta fecha")
                print("Modificación cancelada")
                pausar()
                return
            
            print("\nHoras disponibles:")
            for i, hora in enumerate(horas_disponibles, 1):
                rango = formatear_hora_rango(hora)
                print(f"{i}. {rango}")
            
            try:
                seleccion = int(input("\nSeleccione nueva hora: ").strip())
                if 1 <= seleccion <= len(horas_disponibles):
                    nueva_hora = horas_disponibles[seleccion - 1]
                else:
                    print("❌ Opción inválida. Modificación cancelada")
                    pausar()
                    return
            except ValueError:
                print("❌ Debe ingresar un número. Modificación cancelada")
                pausar()
                return
        else:
            print("❌ Opción inválida. Modificación cancelada")
            pausar()
            return
        
        # Verificar si hay cambios reales
        if nueva_fecha == fecha_anterior and nueva_hora == hora_anterior:
            print("\n⚠️  El horario seleccionado es el mismo que el actual")
            print("No hay cambios que realizar")
            pausar()
            return
        
        # Mostrar resumen de cambios y confirmar
        print("\n" + "━" * 50)
        print("Confirmar cambios:")
        print("━" * 50)
        print(f"Horario anterior: {fecha_anterior} {formatear_hora_rango(hora_anterior)}")
        print(f"Horario nuevo:    {nueva_fecha} {formatear_hora_rango(nueva_hora)}")
        print("━" * 50)
        
        confirmacion = input("\n¿Confirmar modificación? (S/N): ").strip().upper()
        
        if confirmacion == "S":
            # Eliminar reserva anterior
            del reservas[fecha_anterior][hora_anterior]
            
            # Limpiar fecha anterior si no hay más reservas
            if not reservas[fecha_anterior]:
                del reservas[fecha_anterior]
            
            # Crear estructura de nueva fecha si no existe
            if nueva_fecha not in reservas:
                reservas[nueva_fecha] = {}
            
            # Crear nueva reserva con el mismo ID y datos personales
            reservas[nueva_fecha][nueva_hora] = {
                'id': id_reserva,
                'nombre': reserva['nombre'],
                'telefono': reserva['telefono'],
                'correo': reserva['correo'],
                'fecha': nueva_fecha,
                'hora': nueva_hora
            }
            
            print("\n✓ Reservación modificada exitosamente")
            print(f"  Su ID sigue siendo: {id_reserva}")
            pausar()
            break
        else:
            print("\nModificación cancelada")
            pausar()
            return


def cancelar_reservacion(reservas):
    """
    Opción 4: Permite cancelar una reservación usando el ID
    
    Args:
        reservas (dict): Diccionario de todas las reservas
    """
    print("\n" + "=" * 50)
    print("           CANCELAR RESERVACIÓN")
    print("=" * 50)
    
    while True:
        id_reserva = input("\nIngrese su ID de reservación: ").strip().upper()
        
        # Buscar reserva
        reserva = buscar_reserva_por_id(id_reserva, reservas)
        
        if not reserva:
            print("\n❌ ID no encontrado")
            print("\nOpciones:")
            print("1. Reintentar")
            print("2. Volver al menú principal")
            
            opcion = input("\nSeleccione una opción (1-2): ").strip()
            
            if opcion == "1":
                continue
            else:
                break
        else:
            # Mostrar información de la reserva
            print("\n" + "-" * 50)
            print("Información de la reserva:")
            print("-" * 50)
            print(f"Nombre: {reserva['nombre']}")
            print(f"Fecha: {reserva['fecha']}")
            print(f"Hora: {formatear_hora_rango(reserva['hora'])}")
            print("-" * 50)
            
            # Pedir confirmación
            confirmacion = input("\n¿Está seguro de cancelar esta reservación? (S/N): ").strip().upper()
            
            if confirmacion == "S":
                # Eliminar reserva
                fecha = reserva['fecha']
                hora = reserva['hora']
                del reservas[fecha][hora]
                
                # Limpiar fecha si no hay más reservas
                if not reservas[fecha]:
                    del reservas[fecha]
                
                print("\n✓ Reservación eliminada exitosamente")
                pausar()
                break
            else:
                print("\nReservación no cancelada")
                pausar()
                break
