# Documentación - Versión 1.1 + Modificación de Reservas

**Fecha de implementación:** Febrero 2026  
**Versión:** 1.1+  
**Desarrollador anterior:** Fernando Barraza  
**Estado:** Completado y funcional

---

## 📋 Resumen de Cambios Implementados

Esta versión implementa las siguientes características nuevas:

### ✅ Características de v1.1 (Persistencia)
1. **Persistencia de datos en JSON** - Las reservas se guardan automáticamente
2. **Carga automática al inicio** - El sistema recupera las reservas anteriores
3. **Sistema de backups automáticos** - Se crean respaldos antes de cada guardado
4. **Gestión de backups** - Solo se mantienen los últimos 5 backups

### ✅ Características adicionales (adelanto de v2.0)
5. **Modificar reservaciones** - Los usuarios pueden cambiar fecha u hora de sus reservas usando el ID

---

## 📂 Nueva Estructura de Archivos

```
reservas-restaurante/
├── main.py                 # Punto de entrada (MODIFICADO)
├── reservas.py            # Gestión de reservas (MODIFICADO)
├── validaciones.py        # Validaciones (sin cambios)
├── utilidades.py          # Utilidades (sin cambios)
├── persistencia.py        # Nuevo módulo de persistencia (NUEVO)
├── .gitignore             # Archivos a ignorar en git (NUEVO)
├── reservas.json          # Archivo de datos (generado automáticamente)
├── backup/                # Carpeta de backups (generada automáticamente)
│   └── reservas_backup_YYYYMMDD_HHMMSS.json
├── requirements.txt
├── INSTRUCCIONES.md       # Manual de usuario (MODIFICADO)
├── FirstIteration.md      # Documentación v1.0
└── VERSION_1.1.md         # Este archivo (NUEVO)
```

---

## 🔧 Cambios Técnicos Detallados

### 1. Nuevo Módulo: `persistencia.py`

Este módulo maneja todas las operaciones de archivo.

#### Funciones Principales:

**`inicializar_archivos()`**
- Crea el archivo `reservas.json` vacío si no existe
- Crea la carpeta `backup/` si no existe
- Se ejecuta automáticamente al cargar/guardar

**`cargar_reservas() -> dict`**
- Lee el archivo JSON y retorna el diccionario de reservas
- Si el archivo está corrupto, intenta cargar el backup más reciente
- Si no hay backups, retorna un diccionario vacío `{}`
- Maneja excepciones de forma segura

**`guardar_reservas(reservas: dict) -> bool`**
- Guarda las reservas en `reservas.json`
- Crea un backup automático antes de guardar
- Limpia backups antiguos (mantiene solo 5)
- Retorna `True` si fue exitoso, `False` si hubo error

**`crear_backup(reservas: dict) -> bool`**
- Crea una copia de respaldo en `backup/`
- Nombre del archivo: `reservas_backup_YYYYMMDD_HHMMSS.json`
- Retorna `True` si fue exitoso

**`limpiar_backups_antiguos()`**
- Mantiene solo los últimos 5 backups
- Elimina automáticamente los más antiguos

**`cargar_backup_mas_reciente() -> dict`**
- Busca y carga el backup más reciente
- Usada cuando el archivo principal está corrupto
- Retorna `{}` si no hay backups disponibles

**`obtener_info_backups() -> list`**
- Retorna información sobre los backups disponibles
- Útil para futuras funcionalidades (restaurar backup específico)

#### Constantes del Módulo:

```python
ARCHIVO_RESERVAS = "reservas.json"
CARPETA_BACKUP = "backup"
MAX_BACKUPS = 5
```

---

### 2. Modificaciones en `main.py`

#### Cambios en las importaciones:
```python
# ANTES
from reservas import checar_reservas, hacer_reserva, cancelar_reservacion

# AHORA
from reservas import checar_reservas, hacer_reserva, modificar_reservacion, cancelar_reservacion
from persistencia import cargar_reservas, guardar_reservas
```

#### Cambios en el menú:
- **Antes:** 4 opciones
- **Ahora:** 5 opciones (agregada "3. Modificar reservación")

#### Cambios en `menu_principal()`:

**Al inicio:**
```python
# Cargar reservas desde archivo JSON
reservas = cargar_reservas()

# Contar y mostrar reservas cargadas
total_reservas = sum(len(bloques) for bloques in reservas.values())
if total_reservas > 0:
    print(f"✓ {total_reservas} reserva(s) cargada(s)")
```

**Después de cada operación que modifique datos:**
```python
elif opcion == "2":
    hacer_reserva(reservas)
    guardar_reservas(reservas)  # Guardar después de crear
elif opcion == "3":
    modificar_reservacion(reservas)
    guardar_reservas(reservas)  # Guardar después de modificar
elif opcion == "4":
    cancelar_reservacion(reservas)
    guardar_reservas(reservas)  # Guardar después de cancelar
```

**Nota importante:** La opción "1. Checar reservas" NO guarda porque solo consulta, no modifica.

---

### 3. Nueva Función en `reservas.py`

#### `modificar_reservacion(reservas: dict)`

Permite al usuario modificar una reservación existente usando su ID.

**Flujo de la función:**

1. Solicitar ID de reservación
2. Buscar reserva usando `buscar_reserva_por_id()`
3. Si no existe → mostrar opciones (reintentar o salir)
4. Si existe → mostrar datos actuales
5. Mostrar menú de modificación:
   - 1. Cambiar fecha
   - 2. Cambiar hora (mismo día)
   - 3. Cambiar fecha y hora
   - 4. Cancelar modificación
6. Según la opción:
   - Solicitar nueva fecha (si aplica)
   - Mostrar disponibilidad con `mostrar_disponibilidad()`
   - Listar horas disponibles con `listar_horas_disponibles()`
   - Solicitar selección de hora
7. Validar que el nuevo horario sea diferente al actual
8. Mostrar resumen de cambios y pedir confirmación
9. Si confirma:
   - Eliminar reserva del horario anterior
   - Crear reserva en el nuevo horario
   - Preservar el mismo ID y datos personales
   - Mostrar confirmación

**Características importantes:**
- El ID de la reserva **NO cambia**
- Los datos personales (nombre, teléfono, correo) **NO cambian**
- Solo se modifican fecha y/o hora
- Se valida disponibilidad del nuevo horario
- Requiere confirmación antes de aplicar cambios

**Manejo de errores:**
- Validación de formato de fecha
- Validación de selección numérica
- Validación de disponibilidad
- Opción de cancelar en cualquier momento

---

## 📄 Formato del Archivo JSON

### Estructura:

```json
{
  "10/02/2026": {
    "14:00": {
      "id": "A7B2C9K1",
      "nombre": "Juan Pérez",
      "telefono": "555-1234",
      "correo": "juan@email.com",
      "fecha": "10/02/2026",
      "hora": "14:00"
    },
    "19:00": {
      "id": "X3Y9Z1M5",
      "nombre": "María González",
      "telefono": "555-5678",
      "correo": "maria@email.com",
      "fecha": "10/02/2026",
      "hora": "19:00"
    }
  },
  "15/02/2026": {
    "09:00": {
      "id": "Q8W2E4R6",
      "nombre": "Pedro Sánchez",
      "telefono": "555-9999",
      "correo": "pedro@email.com",
      "fecha": "15/02/2026",
      "hora": "09:00"
    }
  }
}
```

### Características del JSON:
- **Encoding:** UTF-8 (para soportar caracteres especiales)
- **Formato:** Indentado con 2 espacios para legibilidad
- **Estructura:** Diccionario de 3 niveles (fecha → hora → datos)
- **Fechas como claves:** Formato DD/MM/YYYY
- **Horas como claves:** Formato HH:00

---

## 🗂️ Sistema de Backups

### Cómo Funciona:

1. **Antes de cada guardado**, se crea un backup automático
2. Los backups se guardan en la carpeta `backup/`
3. Nombre del archivo: `reservas_backup_20260210_153045.json`
4. Solo se mantienen los **últimos 5 backups**
5. Los backups más antiguos se eliminan automáticamente

### Cuándo se Crean Backups:

- Al crear una nueva reserva
- Al modificar una reserva existente
- Al cancelar una reserva

### Recuperación de Backups:

Si el archivo `reservas.json` está corrupto, el sistema:
1. Detecta el error al cargar
2. Busca backups disponibles
3. Carga automáticamente el más reciente
4. Informa al usuario qué backup se cargó

---

## 🧪 Pruebas Recomendadas

### Pruebas de Persistencia:

1. **Crear y verificar:**
   - Crear una reserva
   - Salir del programa
   - Volver a abrir
   - Verificar que la reserva existe

2. **Modificar y verificar:**
   - Modificar una reserva
   - Salir del programa
   - Volver a abrir
   - Verificar que los cambios persisten

3. **Cancelar y verificar:**
   - Cancelar una reserva
   - Salir del programa
   - Volver a abrir
   - Verificar que la reserva ya no existe

### Pruebas de Backups:

4. **Verificar creación de backups:**
   - Crear 3 reservas
   - Verificar que hay 3 archivos en `backup/`

5. **Verificar límite de backups:**
   - Crear 10 reservas (una por una)
   - Verificar que solo hay 5 backups en `backup/`

6. **Recuperación de backup:**
   - Corromper manualmente `reservas.json` (agregar texto inválido)
   - Iniciar el programa
   - Verificar que carga desde el backup automáticamente

### Pruebas de Modificación:

7. **Cambiar solo fecha:**
   - Crear reserva para 10/02/2026 a las 14:00
   - Modificar: opción 1 (cambiar fecha)
   - Cambiar a 15/02/2026 a las 10:00
   - Verificar que el ID se mantiene

8. **Cambiar solo hora:**
   - Crear reserva para 10/02/2026 a las 14:00
   - Modificar: opción 2 (cambiar hora mismo día)
   - Cambiar a 10/02/2026 a las 16:00
   - Verificar que el ID se mantiene

9. **Cambiar fecha y hora:**
   - Crear reserva para 10/02/2026 a las 14:00
   - Modificar: opción 3 (cambiar ambos)
   - Cambiar a 20/02/2026 a las 19:00
   - Verificar que el ID se mantiene

10. **Validación de disponibilidad:**
    - Crear reserva A para 10/02/2026 a las 14:00
    - Crear reserva B para 10/02/2026 a las 16:00
    - Intentar modificar reserva A para 10/02/2026 a las 16:00
    - Verificar que 16:00 NO aparece como disponible

### Pruebas de Errores:

11. **ID inexistente:**
    - Intentar modificar con ID "XXXXXXXX"
    - Verificar que muestra error
    - Verificar que da opción de reintentar

12. **Cancelar modificación:**
    - Iniciar modificación
    - Elegir opción 4 (cancelar)
    - Verificar que no se modificó nada

13. **Mismo horario:**
    - Crear reserva para 10/02/2026 a las 14:00
    - Intentar modificar al mismo horario
    - Verificar que informa que no hay cambios

---

## 🔍 Puntos de Atención para el Siguiente Desarrollador

### 1. Manejo de Archivos

**Ubicación de archivos:**
- Los archivos `reservas.json` y carpeta `backup/` se crean en el **directorio actual** donde se ejecuta `main.py`
- Si el programa se ejecuta desde otro directorio, los archivos se crearán allí

**Recomendación para v1.2:**
- Usar rutas absolutas o configuración de directorio base
- Ejemplo:
  ```python
  import os
  BASE_DIR = os.path.dirname(os.path.abspath(__file__))
  ARCHIVO_RESERVAS = os.path.join(BASE_DIR, "reservas.json")
  ```

### 2. Codificación de Caracteres

- Todos los archivos usan `encoding='utf-8'`
- Esto permite nombres con tildes, ñ, etc.
- **No cambiar** el encoding sin actualizar todos los puntos de lectura/escritura

### 3. Atomicidad de Operaciones

Actualmente, la modificación hace:
1. Eliminar reserva anterior
2. Crear reserva nueva

**Riesgo teórico:** Si el programa se interrumpe entre paso 1 y 2, se pierde la reserva.

**Solución para v1.2:**
- Usar copia temporal del diccionario
- Solo aplicar cambios si todo es exitoso
- Implementar transacciones

### 4. Validación de Fechas Pasadas

**Pendiente:** El sistema actualmente permite reservas en fechas pasadas.

**Para implementar en v1.2:**
```python
from datetime import datetime

def validar_fecha_futura(fecha_str):
    """Valida que la fecha no sea en el pasado"""
    dia, mes, año = map(int, fecha_str.split('/'))
    fecha = datetime(año, mes, dia)
    hoy = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    return fecha >= hoy
```

### 5. Concurrencia

**Limitación actual:** No hay manejo de concurrencia.

Si dos instancias del programa corren simultáneamente:
- Podrían sobrescribir cambios mutuamente
- No hay lock de archivos

**Para v2.0 con interfaz web:**
- Implementar lock de archivos
- O migrar a base de datos con transacciones

---

## 📚 Dependencias

### Librerías Estándar Usadas:

- `json` - Manejo de archivos JSON
- `os` - Operaciones de sistema de archivos
- `datetime` - Manejo de fechas y timestamps
- `shutil` - Operaciones de archivos (importado pero no usado actualmente)
- `random` - Generación de IDs
- `string` - Caracteres para IDs
- `re` - Validación con regex

### Sin Dependencias Externas:

Este proyecto **NO requiere** instalar paquetes adicionales con pip.
Todo usa la biblioteca estándar de Python 3.x.

---

## 🚀 Próximas Mejoras Sugeridas (v1.2)

### Prioridad Alta:

1. **Validar fechas pasadas** - No permitir reservas en fechas anteriores a hoy
2. **Validar formato de teléfono** - Regex para formato consistente
3. **Rutas absolutas** - Evitar problemas con directorio de ejecución
4. **Mensajes de guardado** - Feedback visual al usuario ("Guardando..." / "✓ Guardado")

### Prioridad Media:

5. **Límite de fechas futuras** - No permitir reservas más allá de X meses
6. **Búsqueda de reservas** - Buscar por nombre, teléfono o correo
7. **Listar todas las reservas** - Ver todas las reservas del sistema
8. **Estadísticas básicas** - Días con más reservas, horarios populares

### Prioridad Baja:

9. **Editar datos personales** - Cambiar nombre, teléfono o correo sin cambiar horario
10. **Exportar reporte** - Generar archivo CSV o PDF con reservas
11. **Restaurar backup específico** - Elegir cuál backup cargar
12. **Confirmación por correo** - Enviar correo al crear/modificar/cancelar

---

## 🐛 Bugs Conocidos

**Ninguno reportado hasta el momento.**

El sistema ha sido probado con casos de uso comunes y funciona correctamente.

---

## 📞 Contacto

**Desarrollador de v1.1+:** Fernando Barraza  
**Fecha:** Febrero 2026

Para preguntas sobre esta implementación, revisar:
1. Este documento (VERSION_1.1.md)
2. FirstIteration.md (especificaciones v1.0)
3. INSTRUCCIONES.md (manual de usuario)
4. Código fuente con comentarios

---

## 📝 Notas Finales

### Lo que está funcionando:
✅ Persistencia completa de datos  
✅ Sistema de backups automáticos  
✅ Modificación de reservas  
✅ Manejo de errores robusto  
✅ Interfaz de usuario clara  
✅ Documentación completa  

### Lo que falta para v1.2:
⏳ Validación de fechas pasadas  
⏳ Validación de formato de teléfono  
⏳ Límite de fechas futuras  

### Lo que falta para v2.0:
⏳ Capacidad máxima por bloque  
⏳ Múltiples mesas/salones  
⏳ Editar datos personales  
⏳ Notificaciones por correo  

---

**¡Buena suerte con las próximas versiones! 🚀**
