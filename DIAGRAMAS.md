# Diagramas del Sistema - Reservas de Restaurante

Este documento contiene todos los diagramas de flujo, mapas de funciones y relaciones del sistema.

---

## Tabla de Contenidos

1. [Mapa General del Sistema](#mapa-general-del-sistema)
2. [Diagrama de Flujo del Menú Principal](#diagrama-de-flujo-del-menú-principal)
3. [Inventario de Funciones por Módulo](#inventario-de-funciones-por-módulo)
4. [Diagramas de Flujo Detallados](#diagramas-de-flujo-detallados)
5. [Mapa de Relaciones entre Funciones](#mapa-de-relaciones-entre-funciones)
6. [Flujo de Datos](#flujo-de-datos)

---

## Mapa General del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                       SISTEMA DE RESERVAS                   │
│                     (main.py - Punto de entrada)            │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
              ┌───────────────────────────┐
              │   menu_principal()        │
              │   - Inicializa reservas={}│
              │   - Loop infinito         │
              └───────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────────┐
│   Opción 1    │   │   Opción 2    │   │    Opción 3       │
│ Checar        │   │ Hacer         │   │ Cancelar          │
│ Reservas      │   │ Reserva       │   │ Reservación       │
│               │   │               │   │                   │
│ (reservas.py) │   │ (reservas.py) │   │ (reservas.py)     │
└───────────────┘   └───────────────┘   └───────────────────┘
        │                     │                     │
        └─────────────────────┴─────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌───────────────┐   ┌───────────────┐   ┌───────────────────┐
│ Validaciones  │   │  Utilidades   │   │  Estructura de    │
│               │   │               │   │  Datos            │
│ validaciones  │   │ utilidades.py │   │                   │
│ .py           │   │               │   │  reservas = {}    │
└───────────────┘   └───────────────┘   └───────────────────┘
```

---

## Diagrama de Flujo del Menú Principal

```
                    ┌─────────────────┐
                    │    INICIO       │
                    │   python3       │
                    │    main.py      │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Inicializar:    │
                    │ reservas = {}   │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │  Mostrar Menú   │
                    │   Principal     │
                    │                 │
                    │ 1. Checar       │
                    │ 2. Hacer        │
                    │ 3. Cancelar     │
                    │ 4. Salir        │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │ Usuario elige   │
                    │    opción       │
                    └────────┬────────┘
                             │
        ┌────────────────────┼────────────────────┬──────────────┐
        │                    │                    │              │
        ▼                    ▼                    ▼              ▼
    ┌───────┐          ┌──────────┐         ┌──────────┐   ┌────────┐
    │   1   │          │    2     │         │    3     │   │   4    │
    └───┬───┘          └────┬─────┘         └────┬─────┘   └───┬────┘
        │                   │                     │             │
        ▼                   ▼                     ▼             ▼
┌──────────────┐   ┌──────────────┐     ┌──────────────┐  ┌────────┐
│   checar_    │   │   hacer_     │     │  cancelar_   │  │ Salir  │
│  reservas()  │   │  reserva()   │     │ reservacion()│  │        │
└──────┬───────┘   └──────┬───────┘     └──────┬───────┘  └───┬────┘
       │                   │                     │              │
       └───────────────────┴─────────────────────┘              │
                           │                                    │
                           ▼                                    ▼
                   ┌───────────────┐                      ┌─────────┐
                   │ Volver al     │                      │   FIN   │
                   │    Menú       │                      └─────────┘
                   └───────┬───────┘
                           │
                           └─────────┐
                                     │
                                     ▼
                             (Loop infinito)
```

---

## Inventario de Funciones por Módulo

### 📄 main.py

| Función | Descripción | Parámetros | Retorna |
|---------|-------------|------------|---------|
| `mostrar_menu()` | Muestra el menú principal con las 4 opciones | Ninguno | None |
| `menu_principal()` | Función principal, gestiona el loop del menú y las llamadas | Ninguno | None |

---

### 📄 reservas.py

| Función | Descripción | Parámetros | Retorna |
|---------|-------------|------------|---------|
| `mostrar_disponibilidad(fecha, reservas)` | Muestra tabla con bloques ocupados/disponibles | `fecha: str`<br>`reservas: dict` | None |
| `listar_horas_disponibles(fecha, reservas)` | Retorna lista de horas disponibles | `fecha: str`<br>`reservas: dict` | `list` |
| `checar_reservas(reservas)` | **Opción 1**: Consulta reservas de un día | `reservas: dict` | None |
| `hacer_reserva(reservas, fecha_inicial)` | **Opción 2**: Crea nueva reserva | `reservas: dict`<br>`fecha_inicial: str` (opcional) | None |
| `cancelar_reservacion(reservas)` | **Opción 3**: Cancela reserva por ID | `reservas: dict` | None |

---

### 📄 validaciones.py

| Función | Descripción | Parámetros | Retorna |
|---------|-------------|------------|---------|
| `validar_fecha(fecha)` | Valida formato DD/MM/YYYY y que sea fecha real | `fecha: str` | `bool` |
| `validar_correo(correo)` | Valida formato básico de email | `correo: str` | `bool` |
| `validar_opcion(entrada, opciones_validas)` | Valida que la entrada esté en opciones válidas | `entrada: str`<br>`opciones_validas: list` | `bool` |

---

### 📄 utilidades.py

| Función | Descripción | Parámetros | Retorna |
|---------|-------------|------------|---------|
| `generar_id(reservas)` | Genera ID único de 8 caracteres | `reservas: dict` | `str` |
| `buscar_reserva_por_id(id_reserva, reservas)` | Busca reserva en todo el sistema por ID | `id_reserva: str`<br>`reservas: dict` | `dict` o `None` |
| `obtener_bloques_horarios()` | Retorna lista de bloques de hora | Ninguno | `list` |
| `mostrar_disclaimer()` | Muestra información del restaurante | Ninguno | None |
| `limpiar_pantalla()` | Limpia la terminal | Ninguno | None |
| `formatear_hora_rango(hora)` | Convierte "HH:00" a "HH:00 - HH+1:00" | `hora: str` | `str` |
| `pausar()` | Pausa hasta presionar Enter | Ninguno | None |

---

### 📊 Constantes (utilidades.py)

```python
BLOQUES_HORARIOS = [
    "09:00", "10:00", "11:00", "12:00",
    "13:00", "14:00", "15:00", "16:00",
    "17:00", "18:00", "19:00", "20:00"
]

HORA_APERTURA = 9
HORA_CIERRE = 21
```

---

## Diagramas de Flujo Detallados

### 🔍 Opción 1: Checar Reservas

```
┌──────────────────────────────────────┐
│     checar_reservas(reservas)        │
└──────────────────────────────────────┘
                  │
                  ▼
┌──────────────────────────────────────┐
│ Mostrar título "CHECAR RESERVAS"    │
└──────────────┬───────────────────────┘
               │
               ▼
┌──────────────────────────────────────┐
│    mostrar_disclaimer()              │
│  (info horarios y bloques)           │
└──────────────┬───────────────────────┘
               │
               ▼
       ┌───────────────┐
       │  LOOP         │
       └───┬───────────┘
           │
           ▼
┌──────────────────────────────────────┐
│ Solicitar fecha (DD/MM/YYYY)         │
└──────────────┬───────────────────────┘
               │
               ▼
┌──────────────────────────────────────┐
│     validar_fecha(fecha)             │
└──────────────┬───────────────────────┘
               │
         ┌─────┴─────┐
         │           │
    ¿Válida?         │
    No   │          Sí
         │           │
         ▼           ▼
   ┌─────────┐  ┌──────────────────────┐
   │ Error   │  │ mostrar_disponibilidad│
   │ mensaje │  │     (fecha, reservas) │
   └────┬────┘  └──────────┬────────────┘
        │                  │
        └──────────────────┘
                  │
                  ▼
┌──────────────────────────────────────┐
│ Mostrar opciones:                    │
│ 1. Hacer una reserva                 │
│ 2. Volver al menú principal          │
└──────────────┬───────────────────────┘
               │
         ┌─────┴─────┐
         │           │
      Opción 1    Opción 2
         │           │
         ▼           ▼
┌────────────────┐  ┌─────────┐
│  hacer_reserva │  │  Salir  │
│  (con fecha)   │  │  return │
└────────────────┘  └─────────┘
```

---

### ➕ Opción 2: Hacer una Reserva

```
┌────────────────────────────────────────────┐
│  hacer_reserva(reservas, fecha_inicial)    │
└────────────────────────────────────────────┘
                     │
                     ▼
┌────────────────────────────────────────────┐
│  Mostrar título "HACER UNA RESERVA"        │
└──────────────────┬─────────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────────┐
│       mostrar_disclaimer()                 │
└──────────────────┬─────────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────────┐
│    CAPTURA DE DATOS PERSONALES             │
├────────────────────────────────────────────┤
│  1. Solicitar nombre (validar no vacío)    │
│  2. Solicitar teléfono (validar no vacío)  │
│  3. Solicitar correo (validar_correo())    │
└──────────────────┬─────────────────────────┘
                   │
                   ▼
      ┌────────────────────────┐
      │ LOOP: Selección fecha  │
      │       y hora           │
      └────────┬───────────────┘
               │
               ▼
      ┌────────────────────┐
      │ ¿Hay fecha_inicial?│
      └────┬──────────┬────┘
          Sí         No
           │          │
           │          ▼
           │   ┌──────────────────────┐
           │   │ Solicitar fecha      │
           │   │ validar_fecha()      │
           │   └──────────┬───────────┘
           │              │
           └──────────────┘
                   │
                   ▼
┌────────────────────────────────────────────┐
│  mostrar_disponibilidad(fecha, reservas)   │
└──────────────────┬─────────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────────┐
│  horas_disponibles =                       │
│  listar_horas_disponibles(fecha, reservas) │
└──────────────────┬─────────────────────────┘
                   │
            ┌──────┴──────┐
            │             │
    ¿Hay disponibles?     │
       No    │            Sí
             │             │
             ▼             ▼
    ┌────────────┐  ┌────────────────────────┐
    │ Mensaje    │  │ Mostrar horas          │
    │ "No hay"   │  │ numeradas +            │
    │            │  │ "Revisar otro día"     │
    │ Opciones:  │  └────────┬───────────────┘
    │ 1. Otro día│           │
    │ 2. Volver  │           ▼
    └─────┬──────┘  ┌─────────────────┐
          │         │ Usuario elige:   │
          │         │ - Número de hora │
          │         │ - Otro día       │
          │         └────────┬─────────┘
          │                  │
          │         ┌────────┴────────┐
          │         │                 │
          │    Eligió hora      Otro día
          │         │                 │
          │         ▼                 │
          │  ┌──────────────┐         │
          │  │ hora_        │         │
          │  │ seleccionada │         │
          │  │ = hora       │         │
          │  └──────┬───────┘         │
          │         │                 │
          │         │        ┌────────┘
          │         │        │
          └─────────┼────────┘
                    │
                    ▼
          ¿hora_seleccionada?
                 No │ Sí
                    │  │
        (volver)────┘  │
                       ▼
┌────────────────────────────────────────────┐
│  id_reserva = generar_id(reservas)         │
└──────────────────┬─────────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────────┐
│  Crear estructura en diccionario:          │
│  reservas[fecha][hora] = {                 │
│    'id': id_reserva,                       │
│    'nombre': nombre,                       │
│    'telefono': telefono,                   │
│    'correo': correo,                       │
│    'fecha': fecha,                         │
│    'hora': hora                            │
│  }                                         │
└──────────────────┬─────────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────────┐
│  Mostrar confirmación con ID               │
│  pausar()                                  │
└──────────────────┬─────────────────────────┘
                   │
                   ▼
               [RETURN]
```

---

### ❌ Opción 3: Cancelar Reservación

```
┌────────────────────────────────────────┐
│  cancelar_reservacion(reservas)        │
└────────────────────────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────┐
│ Mostrar título "CANCELAR RESERVACIÓN"  │
└──────────────────┬─────────────────────┘
                   │
                   ▼
         ┌─────────────────┐
         │  LOOP           │
         └─────┬───────────┘
               │
               ▼
┌────────────────────────────────────────┐
│  Solicitar ID de reservación           │
│  (convertir a mayúsculas)              │
└──────────────────┬─────────────────────┘
                   │
                   ▼
┌────────────────────────────────────────┐
│  reserva =                             │
│  buscar_reserva_por_id(id, reservas)   │
└──────────────────┬─────────────────────┘
                   │
            ┌──────┴──────┐
            │             │
       ¿Encontrada?       │
         No │            Sí
            │             │
            ▼             ▼
┌───────────────────┐  ┌────────────────────┐
│ Mensaje           │  │ Mostrar info de    │
│ "ID no encontrado"│  │ la reserva:        │
│                   │  │ - Nombre           │
│ Opciones:         │  │ - Fecha            │
│ 1. Reintentar     │  │ - Hora             │
│ 2. Volver         │  └────────┬───────────┘
└─────┬─────────────┘           │
      │                         ▼
      │              ┌─────────────────────┐
      │              │ ¿Está seguro de     │
      │              │ cancelar? (S/N)     │
      │              └────────┬────────────┘
      │                       │
      │              ┌────────┴────────┐
      │              │                 │
      │             S │                │ N
      │              │                 │
      │              ▼                 ▼
      │    ┌──────────────────┐  ┌─────────┐
      │    │ Eliminar reserva │  │ Mensaje │
      │    │ del diccionario: │  │ "No     │
      │    │                  │  │ cancelada"│
      │    │ del reservas     │  └────┬────┘
      │    │  [fecha][hora]   │       │
      │    │                  │       │
      │    │ Si no hay más    │       │
      │    │ reservas en      │       │
      │    │ fecha: eliminar  │       │
      │    │ fecha completa   │       │
      │    └────────┬─────────┘       │
      │             │                 │
      │             ▼                 │
      │    ┌──────────────────┐       │
      │    │ Mensaje "Reserva│       │
      │    │ eliminada"       │       │
      │    │ pausar()         │       │
      │    └────────┬─────────┘       │
      │             │                 │
      └─────────────┴─────────────────┘
                    │
                    ▼
                [RETURN]
```

---

## Mapa de Relaciones entre Funciones

### Diagrama de Llamadas

```
main.py
└── menu_principal()
    ├── mostrar_menu()
    │
    ├── checar_reservas() ──────────────────┐
    │   ├── mostrar_disclaimer()            │
    │   ├── validar_fecha()                 │
    │   ├── mostrar_disponibilidad()        │
    │   │   ├── obtener_bloques_horarios()  │
    │   │   └── formatear_hora_rango()      │
    │   └── hacer_reserva() ← (recursiva)   │
    │                                        │
    ├── hacer_reserva() ────────────────────┤
    │   ├── mostrar_disclaimer()            │
    │   ├── validar_correo()                │
    │   ├── validar_fecha()                 │
    │   ├── mostrar_disponibilidad()        │
    │   │   ├── obtener_bloques_horarios()  │
    │   │   └── formatear_hora_rango()      │
    │   ├── listar_horas_disponibles()      │
    │   │   └── obtener_bloques_horarios()  │
    │   ├── generar_id()                    │
    │   │   └── buscar_reserva_por_id()     │
    │   ├── formatear_hora_rango()          │
    │   └── pausar()                        │
    │                                        │
    └── cancelar_reservacion() ─────────────┘
        ├── buscar_reserva_por_id()
        ├── formatear_hora_rango()
        └── pausar()
```

---

### Matriz de Dependencias

| Función que llama ↓ / Función llamada → | validar_fecha | validar_correo | generar_id | buscar_reserva_por_id | mostrar_disponibilidad | listar_horas_disponibles | mostrar_disclaimer | formatear_hora_rango | pausar | obtener_bloques_horarios |
|------------------------------------------|---------------|----------------|------------|-----------------------|------------------------|--------------------------|--------------------|--------------------|--------|--------------------------|
| **checar_reservas** | ✓ | | | | ✓ | | ✓ | | | |
| **hacer_reserva** | ✓ | ✓ | ✓ | | ✓ | ✓ | ✓ | ✓ | ✓ | |
| **cancelar_reservacion** | | | | ✓ | | | | ✓ | ✓ | |
| **mostrar_disponibilidad** | | | | | | | | ✓ | | ✓ |
| **listar_horas_disponibles** | | | | | | | | | | ✓ |
| **generar_id** | | | | ✓ | | | | | | |

---

## Flujo de Datos

### Estructura del Diccionario `reservas`

```
reservas (dict)
│
├── "DD/MM/YYYY" (fecha 1)
│   ├── "HH:00" (hora 1)
│   │   ├── 'id': "XXXXXXXX"
│   │   ├── 'nombre': "Nombre Completo"
│   │   ├── 'telefono': "555-1234"
│   │   ├── 'correo': "email@dominio.com"
│   │   ├── 'fecha': "DD/MM/YYYY"
│   │   └── 'hora': "HH:00"
│   │
│   ├── "HH:00" (hora 2)
│   │   └── { ... }
│   │
│   └── "HH:00" (hora n)
│       └── { ... }
│
├── "DD/MM/YYYY" (fecha 2)
│   └── { ... }
│
└── "DD/MM/YYYY" (fecha n)
    └── { ... }
```

---

### Ejemplo Concreto

```python
reservas = {
    "15/02/2026": {
        "09:00": {
            'id': "A7B2C9K1",
            'nombre': "Juan Pérez",
            'telefono': "555-1234",
            'correo': "juan@email.com",
            'fecha': "15/02/2026",
            'hora': "09:00"
        },
        "14:00": {
            'id': "X3Y9Z1M5",
            'nombre': "María González",
            'telefono': "555-5678",
            'correo': "maria@email.com",
            'fecha': "15/02/2026",
            'hora': "14:00"
        }
    },
    "20/02/2026": {
        "19:00": {
            'id': "Q8W2E4R6",
            'nombre': "Pedro Sánchez",
            'telefono': "555-9999",
            'correo': "pedro@email.com",
            'fecha': "20/02/2026",
            'hora': "19:00"
        }
    }
}
```

---

### Flujo de Transformación de Datos

```
ENTRADA                 PROCESO                    SALIDA
────────────────────────────────────────────────────────────

Usuario                                           
  │
  ├─ "15/02/2026"  ──► validar_fecha() ────────► True/False
  │
  ├─ "juan@email"  ──► validar_correo() ───────► True/False
  │
  └─ datos         ──► hacer_reserva()
      personales        │
                        ├─► generar_id() ───────► "A7B2C9K1"
                        │
                        └─► Guardar en
                            reservas[fecha][hora] = {...}


ID: "a7b2c9k1"   ──► .upper() ─────────────────► "A7B2C9K1"
                      │
                      └─► buscar_reserva_por_id()
                          │
                          ├─► Encontrada ──────► dict
                          └─► No encontrada ───► None


"09:00"          ──► formatear_hora_rango() ───► "09:00 - 10:00"
```

---

## Árbol de Archivos del Sistema

```
reservas-restaurante/
│
├── 📄 main.py
│   ├── mostrar_menu()
│   └── menu_principal()
│
├── 📄 reservas.py
│   ├── mostrar_disponibilidad()
│   ├── listar_horas_disponibles()
│   ├── checar_reservas()
│   ├── hacer_reserva()
│   └── cancelar_reservacion()
│
├── 📄 validaciones.py
│   ├── validar_fecha()
│   ├── validar_correo()
│   └── validar_opcion()
│
├── 📄 utilidades.py
│   ├── BLOQUES_HORARIOS (constante)
│   ├── HORA_APERTURA (constante)
│   ├── HORA_CIERRE (constante)
│   ├── generar_id()
│   ├── buscar_reserva_por_id()
│   ├── obtener_bloques_horarios()
│   ├── mostrar_disclaimer()
│   ├── limpiar_pantalla()
│   ├── formatear_hora_rango()
│   └── pausar()
│
├── 📄 README.md (documentación completa)
├── 📄 INSTRUCCIONES.md (guía de uso)
├── 📄 EJEMPLOS_PRUEBA.md (casos de prueba)
├── 📄 DIAGRAMAS.md (este archivo)
├── 📄 requirements.txt (dependencias)
└── 📄 .gitignore
```

---

## Resumen de Funciones por Categoría

### 🎯 Funciones Principales (Flujo del Usuario)

1. **menu_principal()** - Punto de entrada y control del programa
2. **checar_reservas()** - Consultar disponibilidad
3. **hacer_reserva()** - Crear nueva reserva
4. **cancelar_reservacion()** - Eliminar reserva existente

---

### ✅ Funciones de Validación

5. **validar_fecha()** - Validar formato y existencia de fecha
6. **validar_correo()** - Validar formato de email
7. **validar_opcion()** - Validar entrada contra opciones válidas

---

### 🔧 Funciones de Utilidad

8. **generar_id()** - Crear ID único aleatorio
9. **buscar_reserva_por_id()** - Buscar reserva en diccionario
10. **obtener_bloques_horarios()** - Retornar lista de bloques
11. **formatear_hora_rango()** - Convertir hora a rango

---

### 🎨 Funciones de Interfaz

12. **mostrar_menu()** - Mostrar menú principal
13. **mostrar_disclaimer()** - Mostrar info del restaurante
14. **mostrar_disponibilidad()** - Mostrar tabla de bloques
15. **listar_horas_disponibles()** - Listar horas libres
16. **pausar()** - Pausar hasta Enter
17. **limpiar_pantalla()** - Limpiar terminal

---

## Estadísticas del Sistema

| Métrica | Valor |
|---------|-------|
| **Total de funciones** | 17 |
| **Módulos** | 4 (.py) |
| **Funciones principales** | 4 |
| **Funciones auxiliares** | 13 |
| **Constantes globales** | 3 |
| **Líneas de código** | ~500 |
| **Opciones del menú** | 4 |
| **Bloques horarios** | 12 |
| **Formatos de validación** | 2 (fecha, correo) |

---

## Leyenda de Símbolos

```
│  ├  └  ┐  ┘  ┌  ─  ▼  ▲  ◄  ►    Líneas de flujo
┤  ┴  ┬  ┼                        Conectores

✓  ✅                               Correcto / Válido
❌  ✗                               Error / Inválido

📄                                  Archivo Python
📚                                  Documentación
🔍                                  Búsqueda / Consulta
➕                                  Crear / Agregar
❌                                  Eliminar / Cancelar
🔧                                  Utilidad
✅                                  Validación
🎨                                  Interfaz / UI
🎯                                  Función principal
```

---

**Última actualización:** Febrero 2026  
**Versión del documento:** 1.0  
**Autor:** Sistema de Reservas - Equipo de Desarrollo
