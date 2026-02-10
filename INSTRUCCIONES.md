# Instrucciones de Uso

## Cómo ejecutar el programa

### Requisitos
- Python 3.7 o superior

### Pasos para ejecutar

1. Abre una terminal

2. Navega al directorio del proyecto:
```bash
cd /Users/fernandobarraza/Code/PersonalProjects/reservas-restaurante
```

3. Ejecuta el programa:
```bash
python3 main.py
```

## Uso del Sistema

### Menú Principal
Al iniciar el programa verás 5 opciones:
1. Checar reservas
2. Hacer una reserva
3. Modificar reservación
4. Cancelar reservación
5. Salir

### 1. Checar Reservas
- Ingresa una fecha en formato `DD/MM/YYYY` (ejemplo: `15/02/2026`)
- El sistema mostrará todos los bloques de hora (9:00 AM - 9:00 PM)
- Verás qué bloques están ocupados (❌) y cuáles disponibles (✓)
- Podrás hacer una reserva directamente o volver al menú

### 2. Hacer una Reserva
- Ingresa tus datos personales:
  - Nombre completo
  - Número de teléfono
  - Correo electrónico (debe tener formato válido: usuario@dominio.com)
- Ingresa la fecha deseada (formato `DD/MM/YYYY`)
- El sistema mostrará las horas disponibles
- Selecciona una hora o elige "Revisar otro día" para cambiar la fecha
- Al confirmar, recibirás un **ID de reservación** único
- **IMPORTANTE:** Guarda el ID, lo necesitarás para cancelar

### 3. Modificar Reservación
- Ingresa tu ID de reservación
- El sistema mostrará los datos actuales de tu reserva
- Elige qué deseas modificar:
  - Cambiar fecha (manteniendo la misma hora si está disponible)
  - Cambiar hora (en el mismo día)
  - Cambiar fecha y hora
- El sistema mostrará las opciones disponibles
- Confirma los cambios antes de aplicarlos
- Tu ID de reservación permanece igual
- Si el ID no existe, podrás reintentarlo o volver al menú

### 4. Cancelar Reservación
- Ingresa tu ID de reservación
- El sistema mostrará los datos de tu reserva
- Confirma si deseas cancelar (S/N)
- Si el ID no existe, podrás reintentarlo o volver al menú

## Ejemplos de Uso

### Ejemplo de fecha válida
```
15/02/2026
01/03/2026
25/12/2025
```

### Ejemplo de fecha inválida
```
15-02-2026  ❌ (usa / no -)
2026/02/15  ❌ (orden incorrecto)
32/13/2026  ❌ (fecha no existe)
1/2/2026    ❌ (falta el cero)
```

### Ejemplo de correo válido
```
juan@gmail.com
maria.lopez@empresa.com.mx
contacto@restaurante.com
```

### Ejemplo de correo inválido
```
usuario@          ❌
@dominio.com      ❌
usuario.dominio   ❌
```

## Salir del Programa

- Opción 5 en el menú principal
- O presiona `Ctrl + C` en cualquier momento

## Notas Importantes

- **Los datos SÍ se guardan automáticamente** en archivo JSON
- Al iniciar el programa, se cargan las reservas anteriores
- Se crean backups automáticos al guardar cambios
- Los horarios son de 9:00 AM a 9:00 PM
- Cada reserva dura exactamente 1 hora
- Puedes modificar una reserva (cambiar fecha u hora) usando tu ID

## Solución de Problemas

### Error: "ModuleNotFoundError"
Asegúrate de estar en el directorio correcto del proyecto.

### Error: "command not found: python3"
Intenta con `python` en lugar de `python3`:
```bash
python main.py
```

### El programa se cierra inesperadamente
Verifica que tengas Python 3.7 o superior:
```bash
python3 --version
```

## Soporte

Para reportar errores o sugerir mejoras, contacta al equipo de desarrollo.
