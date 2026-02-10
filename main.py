"""
Sistema de Reservas de Restaurante
Punto de entrada principal del programa
"""
from reservas import checar_reservas, hacer_reserva, cancelar_reservacion
from utilidades import limpiar_pantalla


def mostrar_menu():
    """
    Muestra el menú principal del sistema
    """
    print("\n" + "=" * 50)
    print("     SISTEMA DE RESERVAS DE RESTAURANTE")
    print("=" * 50)
    print("\n1. Checar reservas")
    print("2. Hacer una reserva")
    print("3. Cancelar reservación")
    print("4. Salir")
    print("\n" + "=" * 50)


def menu_principal():
    """
    Función principal que gestiona el menú y la navegación del sistema
    """
    # Diccionario principal de reservas (en memoria durante la sesión)
    reservas = {}
    
    print("\n¡Bienvenido al Sistema de Reservas!")
    
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción (1-4): ").strip()
        
        if opcion == "1":
            checar_reservas(reservas)
        elif opcion == "2":
            hacer_reserva(reservas)
        elif opcion == "3":
            cancelar_reservacion(reservas)
        elif opcion == "4":
            print("\n¡Gracias por usar el sistema de reservas!")
            print("¡Hasta luego!\n")
            break
        else:
            print("\n❌ Opción inválida. Por favor seleccione 1, 2, 3 o 4")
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
