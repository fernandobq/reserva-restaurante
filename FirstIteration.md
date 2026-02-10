# Sistema de Reservas de Restaurante

## Descripción del Proyecto

Sistema de gestión de reservas para restaurante que funciona en la terminal. Permite a los usuarios consultar disponibilidad, hacer reservaciones y cancelarlas usando un sistema de ID único.

**Estado actual:** Versión 1.0 - Sin persistencia (datos en memoria durante la sesión)

---

## Características Principales

### Funcionalidades

1. **Checar Reservas**
   - Consultar disponibilidad de un día específico
   - Ver bloques ocupados y disponibles
   - Opción de hacer reserva directamente o volver al menú

2. **Hacer una Reserva**
   - Captura de datos del cliente (nombre, teléfono, correo)
   - Selección de fecha y hora disponible
   - Generación de ID único para la reserva
   - Opción de revisar otros días antes de confirmar

3. **Cancelar Reservación**
   - Búsqueda por ID de reserva
   - Confirmación antes de eliminar
   - Opción de reintentar si el ID no existe

---

## Especificaciones del Restaurante

- **Horario:** 9:00 AM - 9:00 PM
- **Bloques de tiempo:** 1 hora completa
- **Horarios disponibles:** 12 bloques diarios
  - 09:00-10:00
  - 10:00-11:00
  - 11:00-12:00
  - 12:00-13:00
  - 13:00-14:00
  - 14:00-15:00
  - 15:00-16:00
  - 16:00-17:00
  - 17:00-18:00
  - 18:00-19:00
  - 19:00-20:00
  - 20:00-21:00

---

## Estructura de Datos

### Diccionario Principal de Reservas

```python
reservas = {
    "DD/MM/YYYY": {
        "HH:00": {
            "id": "string (6-8 caracteres alfanuméricos)",
            "nombre": "string",
            "telefono": "string",
            "correo": "string (formato email)",
            "fecha": "string (DD/MM/YYYY)",
            "hora": "string (HH:00)"
        }
    }
}
```

### Ejemplo Práctico

```python
reservas = {
    "10/02/2026": {
        "09:00": {
            "id": "A7B2C9K1",
            "nombre": "Juan Pérez",
            "telefono": "555-1234",
            "correo": "juan@email.com",
            "fecha": "10/02/2026",
            "hora": "09:00"
        },
        "14:00": {
            "id": "X3Y9Z1M5",
            "nombre": "María González",
            "telefono": "555-5678",
            "correo": "maria@email.com",
            "fecha": "10/02/2026",
            "hora": "14:00"
        }
    },
    "15/02/2026": {
        "19:00": {
            "id": "Q8W2E4R6",
            "nombre": "Pedro Sánchez",
            "telefono": "555-9999",
            "correo": "pedro@email.com",
            "fecha": "15/02/2026",
            "hora": "19:00"
        }
    }
}
```

---

## Flujo del Programa

### Diagrama de Flujo General

```
┌─────────────────────────────────┐
│      INICIO DEL PROGRAMA        │
└────────────┬────────────────────┘
             │
             ▼
┌─────────────────────────────────┐
│       MENÚ PRINCIPAL            │
│  1. Checar reservas             │
│  2. Hacer una reserva           │
│  3. Cancelar reservación        │
└─────────────────────────────────┘
             │
    ┌────────┴────────┬──────────────┐
    │                 │              │
    ▼                 ▼              ▼
┌───────┐      ┌──────────┐   ┌──────────┐
│ OPC 1 │      │  OPC 2   │   │  OPC 3   │
└───────┘      └──────────┘   └──────────┘
    │                 │              │
    └────────┬────────┴──────────────┘
             │
             ▼
       (Volver al menú)
```

### Flujo Detallado por Opción

#### Opción 1: Checar Reservas

```
1. Mostrar disclaimer (horarios y bloques)
2. Solicitar fecha (DD/MM/YYYY)
3. Validar formato de fecha
4. Verificar si existe la fecha en el diccionario
5. Generar tabla de disponibilidad:
   - Mostrar todos los bloques (09:00 - 21:00)
   - Marcar ocupados: ❌ [OCUPADO]
   - Marcar disponibles: ✓ [DISPONIBLE]
6. Mostrar opciones:
   - 1. Hacer una reserva
   - 2. Volver al menú principal
7. Si elige hacer reserva → ir al flujo de la opción 2
8. Si elige volver → regresar al menú principal
```

#### Opción 2: Hacer una Reserva

```
1. Mostrar disclaimer (horarios y bloques)
2. Solicitar datos personales:
   a. Nombre
   b. Número de teléfono
   c. Correo electrónico (validar formato)
3. LOOP de selección de fecha/hora:
   a. Solicitar fecha (DD/MM/YYYY)
   b. Validar formato
   c. Mostrar disponibilidad del día
   d. Listar SOLO horas disponibles con números:
      1. 09:00 - 10:00
      2. 11:00 - 12:00
      ...
      N. Revisar otro día
   e. Usuario selecciona:
      - Si elige hora: continuar al paso 4
      - Si elige "otro día": volver al paso 3.a
4. Generar ID único (6-8 caracteres alfanuméricos)
5. Crear reserva en el diccionario
6. Mostrar mensaje de confirmación:
   "¡Reserva confirmada!"
   "Su ID de reservación es: [ID]"
   "IMPORTANTE: Guarde este ID para cancelar o modificar su reserva"
7. Volver al menú principal
```

#### Opción 3: Cancelar Reservación

```
1. Solicitar ID de reservación
2. Buscar ID en todas las fechas y horas del diccionario
3. Si NO se encuentra:
   a. Mostrar: "ID no encontrado"
   b. Opciones:
      1. Reintentar (volver al paso 1)
      2. Volver al menú principal
4. Si SÍ se encuentra:
   a. Mostrar información de la reserva:
      - Nombre
      - Fecha
      - Hora
   b. Preguntar: "¿Está seguro de cancelar esta reservación? (S/N)"
   c. Si responde S:
      - Eliminar reserva del diccionario
      - Mostrar: "Reservación eliminada exitosamente"
      - Volver al menú principal
   d. Si responde N:
      - No eliminar nada
      - Volver al menú principal
```

---

## Funciones del Sistema

### Funciones Principales

| Función | Descripción | Parámetros | Retorno |
|---------|-------------|------------|---------|
| `menu_principal()` | Muestra el menú y gestiona la navegación | Ninguno | None |
| `checar_reservas()` | Muestra disponibilidad de un día | Ninguno | None |
| `hacer_reserva()` | Proceso completo de crear una reserva | Ninguno | None |
| `cancelar_reservacion()` | Busca y elimina una reserva por ID | Ninguno | None |

### Funciones Auxiliares

| Función | Descripción | Parámetros | Retorno |
|---------|-------------|------------|---------|
| `validar_fecha(fecha)` | Valida formato DD/MM/YYYY | `fecha: str` | `bool` |
| `validar_correo(correo)` | Valida formato de email | `correo: str` | `bool` |
| `generar_id()` | Crea ID único alfanumérico | Ninguno | `str` |
| `buscar_reserva_por_id(id)` | Busca una reserva en todo el sistema | `id: str` | `dict o None` |
| `mostrar_disponibilidad(fecha)` | Muestra tabla de bloques ocupados/libres | `fecha: str` | None |
| `listar_horas_disponibles(fecha)` | Lista solo horas libres con números | `fecha: str` | `list` |
| `obtener_bloques_horarios()` | Retorna lista de todos los bloques | Ninguno | `list` |

---

## Validaciones

### Formato de Fecha (DD/MM/YYYY)

**Válidos:**
- `10/02/2026`
- `25/12/2025`
- `01/01/2027`

**Inválidos:**
- `10-02-2026` (guiones en lugar de barras)
- `2026/02/10` (orden incorrecto)
- `32/13/2026` (fecha inexistente)
- `1/2/2026` (falta el cero)

**Validación adicional:**
- Verificar que el día sea válido (1-31)
- Verificar que el mes sea válido (1-12)
- Verificar que el año tenga 4 dígitos

### Formato de Correo Electrónico

**Mínimo requerido:**
- Contiene `@`
- Contiene al menos un `.` después del `@`

**Ejemplos válidos:**
- `usuario@dominio.com`
- `nombre.apellido@empresa.com.mx`

### Generación de ID

**Características:**
- Longitud: 6-8 caracteres
- Formato: Mezcla de letras mayúsculas y números
- Debe ser único en todo el sistema

**Ejemplos:**
- `A7B2C9K1`
- `X3Y9Z1M5`
- `Q8W2E4`

---

## Mensajes del Sistema

### Disclaimer (Opciones 1 y 2)

```
════════════════════════════════════════════
             INFORMACIÓN IMPORTANTE
════════════════════════════════════════════
• Todos los bloques son de 1 hora completa
• Solo tiene 1 hora para su reservación
• Horario del restaurante: 9:00 AM - 9:00 PM
════════════════════════════════════════════
```

### Tabla de Disponibilidad

```
Disponibilidad para 10/02/2026:

09:00 - 10:00  [DISPONIBLE] ✓
10:00 - 11:00  [OCUPADO]    ❌
11:00 - 12:00  [DISPONIBLE] ✓
12:00 - 13:00  [DISPONIBLE] ✓
13:00 - 14:00  [DISPONIBLE] ✓
14:00 - 15:00  [OCUPADO]    ❌
15:00 - 16:00  [DISPONIBLE] ✓
16:00 - 17:00  [DISPONIBLE] ✓
17:00 - 18:00  [DISPONIBLE] ✓
18:00 - 19:00  [DISPONIBLE] ✓
19:00 - 20:00  [DISPONIBLE] ✓
20:00 - 21:00  [DISPONIBLE] ✓
```

### Confirmación de Reserva

```
╔════════════════════════════════════════╗
║      ¡RESERVA CONFIRMADA!              ║
╚════════════════════════════════════════╝

Su ID de reservación es: A7B2C9K1

⚠️  IMPORTANTE: Guarde este ID para
   cancelar o modificar su reserva

Fecha: 10/02/2026
Hora: 14:00 - 15:00
Nombre: Juan Pérez
```

---

## Ejemplos de Uso

### Ejemplo 1: Consultar y Hacer Reserva

```
1. Usuario selecciona: 1 (Checar reservas)
2. Sistema muestra disclaimer
3. Sistema solicita: "Ingrese la fecha (DD/MM/YYYY):"
4. Usuario ingresa: "10/02/2026"
5. Sistema muestra tabla de disponibilidad
6. Sistema muestra opciones:
   1. Hacer una reserva
   2. Volver al menú principal
7. Usuario selecciona: 1
8. Sistema solicita datos personales
9. Usuario ingresa datos
10. Sistema muestra horas disponibles
11. Usuario selecciona hora
12. Sistema genera ID y confirma
```

### Ejemplo 2: Cancelar Reserva con ID Incorrecto

```
1. Usuario selecciona: 3 (Cancelar reservación)
2. Sistema solicita: "Ingrese su ID de reservación:"
3. Usuario ingresa: "ABC123"
4. Sistema busca y no encuentra
5. Sistema muestra: "ID no encontrado"
6. Sistema muestra opciones:
   1. Reintentar
   2. Volver al menú principal
7. Usuario selecciona: 1
8. Volver al paso 2
```

### Ejemplo 3: Reservar en Diferentes Días

```
1. Usuario selecciona: 2 (Hacer una reserva)
2. Sistema solicita datos personales
3. Usuario ingresa datos
4. Sistema solicita fecha: "10/02/2026"
5. Sistema muestra disponibilidad (todo ocupado)
6. Usuario selecciona: "Revisar otro día"
7. Sistema solicita fecha: "11/02/2026"
8. Sistema muestra disponibilidad (hay espacios)
9. Usuario selecciona hora disponible
10. Sistema confirma reserva
```

---

## Notas de Implementación

### Tecnología

- **Lenguaje:** Python 3.x
- **Librerías necesarias:**
  - `random` o `uuid` (generación de IDs)
  - `re` (validación de correo con regex)
  - `datetime` (validación de fechas)
  - `os` (opcional, para limpiar pantalla)

### Estructura del Código

```
reservas-restaurante/
├── README.md (este archivo)
├── main.py (punto de entrada, menú principal)
├── reservas.py (funciones de gestión de reservas)
├── validaciones.py (funciones de validación)
└── utilidades.py (funciones auxiliares)
```

### Variables Globales

```python
# Diccionario principal de reservas
reservas = {}

# Lista de todos los bloques horarios disponibles
BLOQUES_HORARIOS = [
    "09:00", "10:00", "11:00", "12:00",
    "13:00", "14:00", "15:00", "16:00",
    "17:00", "18:00", "19:00", "20:00"
]

# Constantes del restaurante
HORA_APERTURA = 9
HORA_CIERRE = 21
```

---

## Limitaciones Actuales (v1.0)

1. **Sin persistencia:** Los datos se pierden al cerrar el programa
2. **Sin límite de capacidad:** No hay restricción de cuántas reservas por hora
3. **Sin edición:** No se pueden modificar reservas, solo cancelar
4. **Sin validación de fechas pasadas:** Se pueden hacer reservas en fechas anteriores
5. **Un solo restaurante:** No hay gestión de múltiples sucursales o salones

---

## Mejoras Futuras (Roadmap)

### Versión 1.1 - Persistencia ✅ COMPLETADO
- [x] Guardar reservas en archivo JSON
- [x] Cargar reservas al iniciar el programa
- [x] Backup automático

### Versión 1.2 - Validaciones Avanzadas
- [ ] No permitir reservas en fechas pasadas
- [ ] Validar que la fecha no sea más de X meses en el futuro
- [ ] Validación de número telefónico (formato)

### Versión 1.3 - Gestión de Capacidad
- [ ] Definir capacidad máxima por bloque horario
- [ ] Mostrar "casi lleno" cuando quedan pocas mesas
- [ ] Sistema de lista de espera

### Versión 2.0 - Funcionalidades Avanzadas
- [x] Editar reservaciones existentes (modificar fecha/hora) ✅ COMPLETADO en v1.1+
- [ ] Editar datos personales (nombre, teléfono, correo)
- [ ] Múltiples mesas/salones
- [ ] Notificaciones por correo
- [ ] Recordatorios automáticos
- [ ] Reportes de ocupación

### Versión 3.0 - Interfaz Web
- [ ] API REST para el backend
- [ ] Frontend web responsive
- [ ] Dashboard de administración
- [ ] Sistema de usuarios (clientes vs staff)

---

## Contribuciones

Al trabajar en este proyecto:

1. **Mantener el estilo:** Código limpio y comentado en español
2. **Validaciones:** Siempre validar inputs del usuario
3. **Experiencia de usuario:** Mensajes claros y amigables
4. **Manejo de errores:** Try-except para evitar crashes
5. **Documentación:** Actualizar este README con cambios importantes

---

## Contacto y Soporte

Para preguntas sobre la implementación o sugerencias de mejoras, contactar al equipo de desarrollo.

---

**Última actualización:** Febrero 2026  
**Versión:** 1.0  
**Estado:** En desarrollo
