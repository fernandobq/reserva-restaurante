# Historial de Cambios

Registro de todas las versiones y cambios del Sistema de Reservas de Restaurante.

---

## [1.1+] - 2026-02-10

### ✨ Nuevas Características

#### Persistencia de Datos (v1.1)
- **Guardado automático en JSON**: Las reservas se guardan automáticamente después de cada operación
- **Carga automática al inicio**: El sistema recupera las reservas previas al iniciar
- **Sistema de backups automáticos**: Se crea un respaldo antes de cada guardado
- **Gestión de backups**: Solo se mantienen los últimos 5 backups para ahorrar espacio
- **Recuperación automática**: Si el archivo principal está corrupto, se carga el backup más reciente

#### Modificar Reservaciones (adelanto de v2.0)
- **Nueva opción en el menú**: "3. Modificar reservación"
- **Tres modos de modificación**:
  - Cambiar solo la fecha
  - Cambiar solo la hora (mismo día)
  - Cambiar fecha y hora
- **Preservación de datos**: El ID y los datos personales se mantienen iguales
- **Validación de disponibilidad**: No permite modificar a horarios ocupados
- **Confirmación de cambios**: Muestra resumen antes de aplicar

### 📄 Archivos Nuevos
- `persistencia.py` - Módulo completo de gestión de archivos
- `.gitignore` - Configuración para ignorar archivos de datos en git
- `VERSION_1.1.md` - Documentación técnica completa para desarrolladores
- `CHANGELOG.md` - Este archivo
- `backup/` - Carpeta para almacenar backups automáticos
- `reservas.json` - Archivo de datos (generado automáticamente)

### 🔄 Archivos Modificados
- `main.py`:
  - Importación de módulos de persistencia
  - Menú actualizado de 4 a 5 opciones
  - Carga de reservas al inicio
  - Guardado automático después de crear/modificar/cancelar
- `reservas.py`:
  - Nueva función `modificar_reservacion()`
  - Actualización de documentación de `cancelar_reservacion()` (ahora es opción 4)
- `INSTRUCCIONES.md`:
  - Documentación de la nueva opción "Modificar reservación"
  - Actualización del menú principal (5 opciones)
  - Información sobre persistencia de datos
  - Actualización de "Notas Importantes"
- `FirstIteration.md`:
  - Marcadas como completadas las tareas de v1.1
  - Marcada como completada la edición de reservaciones de v2.0

### 📚 Sin Cambios
- `validaciones.py` - Sin modificaciones
- `utilidades.py` - Sin modificaciones
- `requirements.txt` - Sin modificaciones (no se requieren dependencias nuevas)

### 🔧 Mejoras Técnicas
- Encoding UTF-8 en todos los archivos para soportar caracteres especiales
- Manejo robusto de errores en operaciones de archivo
- Indentación JSON para mejor legibilidad
- Funciones modulares y reutilizables
- Documentación completa en español

### 🐛 Correcciones
- N/A (primera versión con persistencia)

### 🔒 Seguridad
- Los archivos de datos y backups están en `.gitignore`
- Validación de estructura JSON al cargar
- Manejo seguro de excepciones en operaciones de archivo

### ⚠️ Limitaciones Conocidas
- No valida fechas pasadas (planeado para v1.2)
- No valida formato de teléfono (planeado para v1.2)
- No hay límite de fechas futuras (planeado para v1.2)
- Sin manejo de concurrencia (planeado para v2.0)
- Sin transacciones atómicas (planeado para v1.2)

---

## [1.0] - 2026-02 (Fecha exacta no especificada)

### ✨ Primera Versión

#### Características Implementadas
- **Sistema de menú interactivo** con 4 opciones
- **Checar reservas**: Consultar disponibilidad de un día específico
- **Hacer reservas**: Proceso completo con captura de datos y selección de horario
- **Cancelar reservas**: Eliminación de reservas usando ID único
- **Generación de IDs únicos**: Códigos alfanuméricos de 8 caracteres
- **Validación de datos**: Formato de fecha (DD/MM/YYYY) y correo electrónico
- **Sistema de bloques horarios**: 12 bloques de 1 hora (9:00 AM - 9:00 PM)
- **Interfaz amigable**: Mensajes claros y formato visual atractivo

#### Archivos Iniciales
- `main.py` - Menú principal y navegación
- `reservas.py` - Funciones de gestión de reservas
- `validaciones.py` - Validación de inputs
- `utilidades.py` - Funciones auxiliares
- `INSTRUCCIONES.md` - Manual de usuario
- `FirstIteration.md` - Especificaciones y documentación
- `requirements.txt` - Dependencias (solo librería estándar)

#### Estructura de Datos
- Diccionario anidado de 3 niveles: `{fecha: {hora: {datos}}}`
- Sin persistencia (datos en memoria)

#### Limitaciones Originales
- Sin persistencia de datos
- Sin capacidad de modificar reservas
- Sin límite de capacidad
- Sin validación de fechas pasadas
- Sistema mono-sucursal

---

## Roadmap Futuro

### [1.2] - Validaciones Avanzadas
- [ ] Validar fechas pasadas
- [ ] Validar número telefónico
- [ ] Límite de fechas futuras
- [ ] Rutas absolutas para archivos
- [ ] Transacciones atómicas

### [1.3] - Gestión de Capacidad
- [ ] Capacidad máxima por bloque
- [ ] Indicador "casi lleno"
- [ ] Lista de espera

### [2.0] - Funcionalidades Avanzadas
- [x] Modificar reservaciones (fecha/hora) ✅ Completado en v1.1+
- [ ] Editar datos personales
- [ ] Búsqueda de reservas
- [ ] Múltiples mesas/salones
- [ ] Notificaciones por correo
- [ ] Recordatorios automáticos
- [ ] Reportes y estadísticas

### [3.0] - Interfaz Web
- [ ] API REST con FastAPI/Flask
- [ ] Frontend web responsive
- [ ] Dashboard administrativo
- [ ] Sistema de usuarios
- [ ] Base de datos (PostgreSQL/MySQL)
- [ ] Autenticación y autorización

---

## Formato de Versiones

Este proyecto usa [Semantic Versioning](https://semver.org/):
- **MAJOR.MINOR.PATCH**
- **MAJOR**: Cambios incompatibles con versiones anteriores
- **MINOR**: Nueva funcionalidad compatible con versiones anteriores
- **PATCH**: Correcciones de bugs compatibles

El símbolo `+` (ej: `1.1+`) indica características adicionales más allá del alcance original de esa versión.

---

**Última actualización:** 10 de febrero de 2026  
**Versión actual:** 1.1+  
**Próxima versión planeada:** 1.2
