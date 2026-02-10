# Ejemplos de Prueba del Sistema

Este archivo contiene casos de prueba que puedes usar para verificar el funcionamiento del sistema.

## Prueba 1: Flujo Completo - Reserva Exitosa

### Pasos:
1. Ejecutar: `python3 main.py`
2. Seleccionar opción: `2` (Hacer una reserva)
3. Ingresar datos:
   - Nombre: `Juan Pérez`
   - Teléfono: `555-1234`
   - Correo: `juan@email.com`
   - Fecha: `15/02/2026`
4. Seleccionar hora disponible: `1` (primera opción)
5. Guardar el ID que se muestra (ejemplo: `A7B2C9K1`)

### Resultado esperado:
- ✓ Mensaje de confirmación
- ✓ ID único generado
- ✓ Datos de la reserva mostrados

---

## Prueba 2: Checar Reservas Después de Crear Una

### Pasos:
1. Después de la Prueba 1, volver al menú
2. Seleccionar opción: `1` (Checar reservas)
3. Ingresar fecha: `15/02/2026`

### Resultado esperado:
- ✓ Ver la hora reservada marcada como [OCUPADO] ❌
- ✓ Las demás horas como [DISPONIBLE] ✓
- ✓ No se muestra información personal

---

## Prueba 3: Cancelar Reservación con ID Correcto

### Pasos:
1. Seleccionar opción: `3` (Cancelar reservación)
2. Ingresar el ID de la Prueba 1 (ejemplo: `A7B2C9K1`)
3. Confirmar con: `S`

### Resultado esperado:
- ✓ Mostrar datos de la reserva
- ✓ Mensaje de confirmación
- ✓ Reserva eliminada exitosamente

---

## Prueba 4: Cancelar Reservación con ID Incorrecto

### Pasos:
1. Seleccionar opción: `3` (Cancelar reservación)
2. Ingresar ID falso: `XXXXX`
3. Seleccionar: `2` (Volver al menú)

### Resultado esperado:
- ✓ Mensaje "ID no encontrado"
- ✓ Opción de reintentar o volver
- ✓ No se elimina nada

---

## Prueba 5: Validación de Fecha Incorrecta

### Pasos:
1. Seleccionar opción: `2` (Hacer una reserva)
2. Ingresar datos personales válidos
3. Probar fechas inválidas:
   - `15-02-2026` (guiones)
   - `2026/02/15` (orden incorrecto)
   - `32/13/2026` (fecha inexistente)

### Resultado esperado:
- ✓ Mensaje de error en cada caso
- ✓ Solicitar fecha nuevamente
- ✓ No permite continuar hasta fecha válida

---

## Prueba 6: Validación de Correo Incorrecto

### Pasos:
1. Seleccionar opción: `2` (Hacer una reserva)
2. Ingresar nombre y teléfono válidos
3. Probar correos inválidos:
   - `usuario` (sin @)
   - `usuario@` (sin dominio)
   - `@dominio.com` (sin usuario)

### Resultado esperado:
- ✓ Mensaje de error en cada caso
- ✓ Solicitar correo nuevamente
- ✓ No permite continuar hasta correo válido

---

## Prueba 7: Revisar Otro Día Durante Reserva

### Pasos:
1. Seleccionar opción: `2` (Hacer una reserva)
2. Ingresar datos personales
3. Ingresar fecha: `15/02/2026`
4. Ver horas disponibles
5. Seleccionar última opción (Revisar otro día)
6. Ingresar nueva fecha: `16/02/2026`
7. Seleccionar hora de esta nueva fecha

### Resultado esperado:
- ✓ Permite cambiar de fecha
- ✓ Muestra disponibilidad de nueva fecha
- ✓ Reserva se crea en la fecha final seleccionada

---

## Prueba 8: Día con Todos los Horarios Ocupados

### Preparación:
Crear 12 reservas para el mismo día (ocupar todos los bloques)

### Pasos:
1. Seleccionar opción: `2` (Hacer una reserva)
2. Ingresar datos personales
3. Ingresar fecha del día ocupado

### Resultado esperado:
- ✓ Mensaje "No hay horarios disponibles"
- ✓ Opción de revisar otro día o volver al menú
- ✓ No muestra lista de horas (porque no hay)

---

## Prueba 9: Checar Reservas y Hacer Reserva Directa

### Pasos:
1. Seleccionar opción: `1` (Checar reservas)
2. Ingresar fecha: `20/02/2026`
3. Ver disponibilidad
4. Seleccionar opción: `1` (Hacer una reserva)
5. Ingresar datos personales
6. La fecha ya debería estar cargada

### Resultado esperado:
- ✓ Flujo fluido de consulta a reserva
- ✓ No pide fecha nuevamente (usa la consultada)
- ✓ Reserva se crea exitosamente

---

## Prueba 10: Múltiples Reservas en el Mismo Día

### Pasos:
1. Crear 3 reservas diferentes:
   - Reserva 1: `Juan` - `15/02/2026` - `09:00`
   - Reserva 2: `María` - `15/02/2026` - `14:00`
   - Reserva 3: `Pedro` - `15/02/2026` - `19:00`
2. Checar reservas del `15/02/2026`

### Resultado esperado:
- ✓ Solo 3 bloques marcados como ocupados
- ✓ Los demás bloques disponibles
- ✓ No se muestran nombres de los clientes

---

## Casos Extremos a Probar

### Nombres con Caracteres Especiales
- `José María Ñúñez`
- `O'Connor`
- `Jean-Pierre`

### Correos con Múltiples Puntos
- `nombre.apellido@empresa.com.mx`
- `usuario.test@gmail.com`

### Fechas Límite
- `01/01/2026` (primer día del año)
- `31/12/2026` (último día del año)
- `29/02/2024` (año bisiesto)

### IDs con Diferentes Longitudes
El sistema genera IDs de 6-8 caracteres, probar con varios para cancelación.

---

## Script Automatizado de Prueba (Opcional)

Si quieres automatizar las pruebas, puedes crear reservas de prueba:

```python
# Ejecutar en consola de Python interactiva
from reservas import hacer_reserva
from validaciones import validar_fecha, validar_correo

# Prueba de validaciones
print(validar_fecha("15/02/2026"))  # True
print(validar_fecha("15-02-2026"))  # False
print(validar_correo("test@email.com"))  # True
print(validar_correo("invalid"))  # False
```

---

## Checklist de Funcionalidades

Marca cada funcionalidad después de probarla:

- [ ] Menu principal se muestra correctamente
- [ ] Opción 1: Checar reservas funciona
- [ ] Opción 2: Hacer reserva funciona
- [ ] Opción 3: Cancelar reserva funciona
- [ ] Opción 4: Salir funciona
- [ ] Validación de fecha (formato correcto)
- [ ] Validación de fecha (fecha válida)
- [ ] Validación de correo
- [ ] Generación de ID único
- [ ] Buscar reserva por ID (encontrado)
- [ ] Buscar reserva por ID (no encontrado)
- [ ] Mostrar disponibilidad correctamente
- [ ] Listar solo horas disponibles
- [ ] Opción "Revisar otro día"
- [ ] Cancelación con confirmación
- [ ] Cancelación sin confirmación
- [ ] Disclaimer se muestra en opciones 1 y 2
- [ ] Formato de fecha solicitado (DD/MM/YYYY)
- [ ] Manejo de día sin espacios disponibles
- [ ] Múltiples reservas en un día
- [ ] Múltiples reservas en días diferentes
- [ ] Volver al menú desde cada opción
- [ ] Datos NO se persisten al cerrar
- [ ] Manejo de interrupciones (Ctrl+C)

---

## Notas para el Tester

- **Sesión:** Recuerda que los datos solo existen durante la sesión actual
- **IDs:** Guarda los IDs generados para poder probar la cancelación
- **Formato:** Siempre usa DD/MM/YYYY para fechas
- **Correos:** Deben tener @ y un punto después del @
- **Horarios:** Solo de 9:00 AM a 9:00 PM (12 bloques)
