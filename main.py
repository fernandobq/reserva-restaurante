"""
Sistema de Reservas de Restaurante
Punto de entrada principal del programa
"""
from reservas import checar_reservas, hacer_reserva, modificar_reservacion, cancelar_reservacion
from persistencia import cargar_reservas, guardar_reservas

def mostrar_menu():
    """
    Muestra el menú principal del sistema
    """
    print("\n" + "=" * 50)
    print("     SISTEMA DE RESERVAS DE RESTAURANTE")
    print("=" * 50)
    print("\n1. Checar reservas")
    print("2. Hacer una reserva")
    print("3. Modificar reservación")
    print("4. Cancelar reservación")
    print("5. Salir")
    print("\n" + "=" * 50)


def menu_principal():
    """
    Función principal que gestiona el menú y la navegación del sistema
    """
    print("\n¡Bienvenido al Sistema de Reservas!")
    print("\nCargando datos...")
    
    # Cargar reservas desde archivo JSON
    reservas = cargar_reservas()
    
    # Contar reservas cargadas
    total_reservas = sum(len(bloques) for bloques in reservas.values())
    if total_reservas > 0:
        print(f"✓ {total_reservas} reserva(s) cargada(s)")
    
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción (1-5): ").strip()
        
        if opcion == "1":
            checar_reservas(reservas)
        elif opcion == "2":
            # Hacer una reserva y guardar cambios
            hacer_reserva(reservas)
            guardar_reservas(reservas)
        elif opcion == "3":
            # Modificar reservación y guardar cambios
            modificar_reservacion(reservas)
            guardar_reservas(reservas)
        elif opcion == "4":
            # Cancelar reservación y guardar cambios
            cancelar_reservacion(reservas)
            guardar_reservas(reservas)
        elif opcion == "5":
            print("\n¡Gracias por usar el sistema de reservas!")
            print("¡Hasta luego!\n")
            break
        else:
            print("\n❌ Opción inválida. Por favor seleccione 1, 2, 3, 4 o 5")
            input("\nPresione Enter para continuar...")


if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario")
        print("¡Hasta luego!\n")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("Por favor, contacte al administrador del sistema\n")
