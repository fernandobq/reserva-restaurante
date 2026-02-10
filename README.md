# Sistema de Reservas de Restaurante 🍽️

Sistema de gestión de reservas para restaurantes desarrollado en Python. Permite a los clientes hacer, consultar, modificar y cancelar reservaciones de manera sencilla a través de una interfaz de línea de comandos.

## 📋 Tabla de Contenidos

- [Características](#-características)
- [Requisitos](#-requisitos)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Arquitectura](#-arquitectura)
- [Persistencia de Datos](#-persistencia-de-datos)
- [Funcionalidades Detalladas](#-funcionalidades-detalladas)
- [Validaciones](#-validaciones)
- [Ejemplos de Uso](#-ejemplos-de-uso)
- [Notas Técnicas](#-notas-técnicas)

## ✨ Características

- **Gestión de reservas completa**: crear, consultar, modificar y cancelar reservaciones
- **Sistema de IDs únicos**: cada reserva tiene un identificador alfanumérico de 8 caracteres
- **Validación de datos**: verificación de formatos de fecha, correo electrónico y opciones
- **Persistencia automática**: guardado automático en JSON con sistema de backups
- **Interfaz intuitiva**: menús claros y mensajes informativos
- **Consulta de disponibilidad**: visualización rápida de horarios ocupados y disponibles
- **Sistema de backups**: creación automática de copias de seguridad antes de cada modificación
- **Sin dependencias externas**: utiliza solo librerías estándar de Python

## 📦 Requisitos

- **Python 3.7 o superior**
- No se requieren dependencias externas (solo librerías estándar)

### Librerías estándar utilizadas:
- `random` - Generación de IDs únicos
- `string` - Manipulación de caracteres
- `re` - Expresiones regulares para validaciones
- `datetime` - Validación y manejo de fechas
- `json` - Persistencia de datos
- `os` - Operaciones del sistema
- `shutil` - Utilidades de archivos

## 🚀 Instalación

1. **Clonar o descargar el proyecto**
   ```bash
   cd /ruta/al/proyecto/reservas-restaurante
   ```

2. **Verificar versión de Python**
   ```bash
   python3 --version
   ```
   Debe ser Python 3.7 o superior.

3. **Ejecutar el programa**
   ```bash
   python3 main.py
   ```

No es necesario instalar dependencias adicionales ya que el proyecto utiliza únicamente librerías estándar de Python.

## 🎯 Uso

### Inicio del Sistema

Al ejecutar `python3 main.py`, el sistema:
1. Carga las reservas existentes desde `reservas.json`
2. Muestra el número de reservas cargadas
3. Presenta el menú principal con 5 opciones

### Menú Principal

```
==================================================
     SISTEMA DE RESERVAS DE RESTAURANTE
==================================================

1. Checar reservas
2. Hacer una reserva
3. Modificar reservación
4. Cancelar reservación
5. Salir

==================================================
```

## 📁 Estructura del Proyecto

```
reservas-restaurante/
│
├── main.py                 # Punto de entrada del programa
├── reservas.py             # Lógica de gestión de reservas
├── validaciones.py         # Módulo de validación de datos
├── utilidades.py           # Funciones auxiliares y constantes
├── persistencia.py         # Sistema de guardado y backups
│
├── reservas.json           # Base de datos de reservas (generado)
├── backup/                 # Carpeta de backups (generada)
│   └── reservas_backup_*.json
│
├── README.md               # Documentación principal
├── INSTRUCCIONES.md        # Guía de uso para usuarios
├── requirements.txt        # Información sobre dependencias
└── .gitignore             # Archivos ignorados por Git
```

## 🏗️ Arquitectura

### Módulos del Sistema

#### 1. **main.py** - Controlador Principal
- Gestiona el flujo del programa
- Muestra el menú principal
- Coordina las llamadas entre módulos
- Maneja excepciones globales

#### 2. **reservas.py** - Lógica de Negocio
Funciones principales:
- `checar_reservas(reservas)` - Consulta disponibilidad por fecha
- `hacer_reserva(reservas, fecha_inicial)` - Crea nueva reservación
- `modificar_reservacion(reservas)` - Modifica fecha/hora de reserva existente
- `cancelar_reservacion(reservas)` - Elimina una reservación
- `mostrar_disponibilidad(fecha, reservas)` - Muestra tabla de disponibilidad
- `listar_horas_disponibles(fecha, reservas)` - Retorna horas libres

#### 3. **validaciones.py** - Validación de Datos
Funciones:
- `validar_fecha(fecha)` - Valida formato DD/MM/YYYY y fecha real
- `validar_correo(correo)` - Valida formato básico de email
- `validar_opcion(entrada, opciones_validas)` - Valida opciones de menú

#### 4. **utilidades.py** - Funciones Auxiliares
Constantes:
- `BLOQUES_HORARIOS` - Lista de horas disponibles (09:00 - 20:00)
- `HORA_APERTURA = 9` - Hora de apertura
- `HORA_CIERRE = 21` - Hora de cierre

Funciones:
- `generar_id(reservas)` - Genera ID único de 8 caracteres
- `buscar_reserva_por_id(id_reserva, reservas)` - Busca reserva en todo el sistema
- `obtener_bloques_horarios()` - Retorna lista de horarios disponibles
- `formatear_hora_rango(hora)` - Convierte "09:00" a "09:00 - 10:00"
- `mostrar_disclaimer()` - Muestra información importante
- `pausar()` - Pausa para que el usuario lea mensajes

#### 5. **persistencia.py** - Gestión de Datos
Constantes:
- `ARCHIVO_RESERVAS = "reservas.json"`
- `CARPETA_BACKUP = "backup"`
- `MAX_BACKUPS = 5` - Número máximo de backups a mantener

Funciones:
- `inicializar_archivos()` - Crea archivos y carpetas necesarias
- `cargar_reservas()` - Carga reservas desde JSON
- `guardar_reservas(reservas)` - Guarda reservas con backup automático
- `crear_backup(reservas)` - Crea copia de seguridad con timestamp
- `limpiar_backups_antiguos()` - Mantiene solo los últimos 5 backups
- `cargar_backup_mas_reciente()` - Recupera backup más reciente si hay error

### Estructura de Datos

#### Formato de Reservas en Memoria (Python)
```python
{
    "15/02/2026": {
        "09:00": {
            "id": "A1B2C3D4",
            "nombre": "Juan Pérez",
            "telefono": "5551234567",
            "correo": "juan@example.com",
            "fecha": "15/02/2026",
            "hora": "09:00"
        },
        "14:00": {
            "id": "X9Y8Z7W6",
            "nombre": "María López",
            "telefono": "5559876543",
            "correo": "maria@example.com",
            "fecha": "15/02/2026",
            "hora": "14:00"
        }
    },
    "16/02/2026": {
        "12:00": { ... }
    }
}
```

#### Formato en reservas.json
```json
{
  "15/02/2026": {
    "09:00": {
      "id": "A1B2C3D4",
      "nombre": "Juan Pérez",
      "telefono": "5551234567",
      "correo": "juan@example.com",
      "fecha": "15/02/2026",
      "hora": "09:00"
    }
  }
}
```

## 💾 Persistencia de Datos

### Sistema de Guardado

1. **Carga Inicial**: Al iniciar el programa, se cargan las reservas desde `reservas.json`
2. **Guardado Automático**: Después de crear, modificar o cancelar una reserva
3. **Backup Automático**: Antes de cada guardado se crea un backup
4. **Recuperación**: Si el archivo principal está corrupto, se carga el backup más reciente

### Sistema de Backups

- **Ubicación**: Carpeta `backup/`
- **Formato**: `reservas_backup_YYYYMMDD_HHMMSS.json`
- **Máximo**: Se mantienen los últimos 5 backups
- **Automático**: Se crean antes de cada guardado
- **Limpieza**: Los backups antiguos se eliminan automáticamente

Ejemplo de nombres de backup:
```
backup/
├── reservas_backup_20260210_143025.json
├── reservas_backup_20260210_150130.json
├── reservas_backup_20260210_161545.json
├── reservas_backup_20260210_172200.json
└── reservas_backup_20260210_183315.json
```

## 🔧 Funcionalidades Detalladas

### 1. Checar Reservas

**Propósito**: Consultar la disponibilidad de un día específico

**Flujo**:
1. Usuario ingresa fecha en formato DD/MM/YYYY
2. Sistema valida la fecha
3. Muestra tabla con todos los bloques horarios (9:00 - 21:00)
4. Indica qué bloques están ocupados (❌) y disponibles (✓)
5. Ofrece opción de hacer reserva directamente

**Salida de ejemplo**:
```
Disponibilidad para 15/02/2026:
----------------------------------------
09:00 - 10:00  [OCUPADO]    ❌
10:00 - 11:00  [DISPONIBLE] ✓
11:00 - 12:00  [DISPONIBLE] ✓
12:00 - 13:00  [OCUPADO]    ❌
...
----------------------------------------
```

### 2. Hacer una Reserva

**Propósito**: Crear una nueva reservación

**Flujo**:
1. Solicita datos personales (nombre, teléfono, correo)
2. Valida el correo electrónico
3. Solicita fecha deseada
4. Muestra disponibilidad de ese día
5. Lista solo las horas disponibles con números
6. Usuario selecciona hora o puede revisar otro día
7. Genera ID único de 8 caracteres
8. Guarda reserva y muestra confirmación con el ID

**Características**:
- Permite cambiar de fecha sin salir del proceso
- Maneja días completamente ocupados
- Genera IDs únicos alfanuméricos (ej: "A1B2C3D4")
- Guardado automático al confirmar

### 3. Modificar Reservación

**Propósito**: Cambiar fecha u hora de una reserva existente

**Flujo**:
1. Solicita ID de reservación
2. Busca y muestra datos actuales
3. Ofrece 3 opciones:
   - Cambiar solo la fecha
   - Cambiar solo la hora (mismo día)
   - Cambiar fecha y hora
4. Muestra disponibilidad de la nueva fecha
5. Solicita confirmación mostrando comparación
6. Actualiza la reserva manteniendo el mismo ID

**Características**:
- El ID permanece igual después de modificar
- Valida que la nueva hora esté disponible
- Muestra comparación antes/después
- Permite cancelar en cualquier momento
- Manejo de errores si el ID no existe

### 4. Cancelar Reservación

**Propósito**: Eliminar una reserva del sistema

**Flujo**:
1. Solicita ID de reservación
2. Busca y muestra datos de la reserva
3. Solicita confirmación (S/N)
4. Elimina la reserva y libera el horario
5. Guarda cambios automáticamente

**Características**:
- Requiere confirmación explícita
- Limpia fechas vacías del diccionario
- Manejo de IDs inexistentes con opción de reintentar

## ✅ Validaciones

### Validación de Fechas

```python
# Formato válido: DD/MM/YYYY
validar_fecha("15/02/2026")  # ✓ True
validar_fecha("32/13/2026")  # ✗ False (fecha inválida)
validar_fecha("15-02-2026")  # ✗ False (separador incorrecto)
validar_fecha("2026/02/15")  # ✗ False (orden incorrecto)
```

**Criterios**:
- Formato exacto: DD/MM/YYYY
- Día, mes y año deben ser números
- La fecha debe existir en el calendario
- Se valida usando `datetime` para verificar fechas reales

### Validación de Correos

```python
# Formato básico: usuario@dominio.ext
validar_correo("juan@gmail.com")        # ✓ True
validar_correo("maria.lopez@empresa.mx") # ✓ True
validar_correo("usuario@")               # ✗ False
validar_correo("@dominio.com")           # ✗ False
validar_correo("usuario.dominio")        # ✗ False
```

**Criterios**:
- Debe contener exactamente un @
- Debe tener texto antes del @
- Debe tener dominio después del @
- El dominio debe contener al menos un punto

### Validación de IDs

- **Generación**: 8 caracteres alfanuméricos (A-Z, 0-9)
- **Unicidad**: Se verifica que no exista antes de asignar
- **Búsqueda**: Se busca en todas las fechas y horas del sistema
- **Formato de entrada**: Se convierte a mayúsculas automáticamente

## 📝 Ejemplos de Uso

### Ejemplo 1: Consultar Disponibilidad

```
Usuario selecciona: 1. Checar reservas
Ingresa fecha: 15/02/2026

Sistema muestra:
Disponibilidad para 15/02/2026:
----------------------------------------
09:00 - 10:00  [OCUPADO]    ❌
10:00 - 11:00  [DISPONIBLE] ✓
11:00 - 12:00  [DISPONIBLE] ✓
...

Usuario puede:
1. Hacer una reserva (va directo a reservar con fecha precargada)
2. Volver al menú principal
```

### Ejemplo 2: Hacer una Reserva Completa

```
Usuario selecciona: 2. Hacer una reserva

1. Ingresa datos:
   Nombre: Juan Pérez
   Teléfono: 5551234567
   Correo: juan@example.com

2. Selecciona fecha: 15/02/2026
   Sistema muestra disponibilidad

3. Horas disponibles:
   1. 10:00 - 11:00
   2. 11:00 - 12:00
   3. 15:00 - 16:00
   4. Revisar otro día

4. Selecciona opción: 2

Sistema confirma:
╔════════════════════════════════════════════════╗
║           ¡RESERVA CONFIRMADA!                 ║
╚════════════════════════════════════════════════╝

Su ID de reservación es: A1B2C3D4

⚠️  IMPORTANTE: Guarde este ID para
   cancelar o modificar su reserva

Fecha: 15/02/2026
Hora: 11:00 - 12:00
Nombre: Juan Pérez
```

### Ejemplo 3: Modificar una Reservación

```
Usuario selecciona: 3. Modificar reservación
Ingresa ID: A1B2C3D4

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Reserva encontrada:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Nombre: Juan Pérez
Fecha actual: 15/02/2026
Hora actual: 11:00 - 12:00
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

¿Qué desea modificar?
1. Cambiar fecha
2. Cambiar hora (mismo día)
3. Cambiar fecha y hora
4. Cancelar modificación

Usuario selecciona: 2
Sistema muestra horas disponibles del mismo día
Usuario selecciona nueva hora: 15:00

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Confirmar cambios:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Horario anterior: 15/02/2026 11:00 - 12:00
Horario nuevo:    15/02/2026 15:00 - 16:00
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

¿Confirmar modificación? (S/N): S

✓ Reservación modificada exitosamente
  Su ID sigue siendo: A1B2C3D4
```

### Ejemplo 4: Cancelar una Reservación

```
Usuario selecciona: 4. Cancelar reservación
Ingresa ID: A1B2C3D4

--------------------------------------------------
Información de la reserva:
--------------------------------------------------
Nombre: Juan Pérez
Fecha: 15/02/2026
Hora: 15:00 - 16:00
--------------------------------------------------

¿Está seguro de cancelar esta reservación? (S/N): S

✓ Reservación eliminada exitosamente
```

## 🔍 Notas Técnicas

### Horarios del Restaurante

- **Apertura**: 9:00 AM
- **Cierre**: 9:00 PM (última reserva a las 8:00 PM)
- **Bloques**: 12 bloques de 1 hora cada uno
- **Duración de reserva**: Exactamente 1 hora

### Generación de IDs

```python
# Ejemplo de IDs generados:
A1B2C3D4
X9Y8Z7W6
K5L6M7N8
```

- **Longitud**: 8 caracteres
- **Caracteres**: A-Z (mayúsculas) y 0-9
- **Espacio de IDs posibles**: 36^8 = 2,821,109,907,456 combinaciones
- **Probabilidad de colisión**: Extremadamente baja

### Manejo de Errores

El sistema maneja los siguientes errores:

1. **Fecha inválida**: Formato incorrecto o fecha inexistente
2. **Correo inválido**: No cumple formato básico de email
3. **ID no encontrado**: Ofrece reintentar o volver al menú
4. **Día completamente ocupado**: Ofrece revisar otro día
5. **Archivo JSON corrupto**: Carga el backup más reciente
6. **Interrupción por teclado (Ctrl+C)**: Cierre limpio del programa
7. **Errores inesperados**: Mensaje genérico y cierre controlado

### Rendimiento

- **Búsqueda por ID**: O(n×m) donde n = fechas, m = horas por fecha
- **Guardado**: Automático después de cada operación de escritura
- **Backups**: Se limpian automáticamente (mantiene solo 5 más recientes)

### Encoding

- **Archivos JSON**: UTF-8 con `ensure_ascii=False`
- **Soporta**: Caracteres especiales y acentos en nombres
- **Ejemplo**: "María José González" se guarda correctamente

## 🛠️ Mejoras Futuras Potenciales

Algunas ideas para expandir el sistema:

- [ ] Interfaz gráfica (GUI) con tkinter o PyQt
- [ ] Base de datos SQL en lugar de JSON
- [ ] Sistema de autenticación para administradores
- [ ] Envío de correos de confirmación
- [ ] Recordatorios automáticos por SMS/email
- [ ] Capacidad de reservar múltiples mesas
- [ ] Sistema de lista de espera
- [ ] Reportes y estadísticas de ocupación
- [ ] API REST para integración web/móvil
- [ ] Soporte multiidioma

## 📄 Licencia

Este proyecto es un sistema educativo/demostración. Úsalo libremente para aprender o como base para tus propios proyectos.

## 👨‍💻 Autor

Fernando Barraza

---

**Versión del Sistema**: 1.1  
**Última actualización**: Febrero 2026  
**Python requerido**: 3.7+
