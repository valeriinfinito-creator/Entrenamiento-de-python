# VitalGym - Sistema de consola en Python
Aplicación de consola para la administración de un centro deportivo (VitalGym), permite administrar miembros, asistencias, entrenamientos, pagos y generar reportes mensuales. Toda la persistencia se realiza en archivos CSV.

## Archivos 
`main.py` - punto de entrada y menú principal.
`usuarios.py` - autenticación (lee `usuarios.csv`).
`miembros.py` - gestión de miembros.
`asistencias.py` - registro de entradas/salidas.
`entrenamientos.py` - registro de entrenamientos y cálculo de calorías.
`pagos.py` - registro de pagos y renovación de planes.
`reportes.py` - generación de reportes mensuales en CSV.

## CSV necesarios
`usuarios.csv`: `usuario,contrasena,rol`
`miembros.csv`: `miembro_id,nombre,documento,telefono,correo,plan,fecha_inicio,fecha_fin_plan,estado`
`asistencias.csv`: `asistencia_id,miembro_id,nombre,fecha,hora,tipo`
`pagos.csv`: `pago_id,miembro_id,nombre,monto,fecha_pago,mes_pagado,año,metodo`
`entrenamientos.csv`: `entrenamiento_id,miembro_id,fecha,duracion_min,tipo,calorias_estimadas`

Formato de fechas: `YYYY-MM-DD`. Hora: `HH:MM:SS`.

## Reglas de negocio
Solo miembros `ACTIVO` pueden registrar asistencia o entrenamiento.
Al iniciar, el sistema actualiza estados: si `fecha_fin_plan` < hoy → `INACTIVO`.
Un pago renueva el plan por 30 días:
Si `fecha_fin_plan` está en el pasado, la renovación parte desde hoy.
Si no, se suman 30 días a la fecha existente.
No se permiten pagos duplicados para el mismo mes y año por miembro.
Cálculo de calorías:
  `CARDIO`: duracion * 8
  `FUERZA`: duracion * 5
  `HIIT`: duracion * 12
  `ESTIRAMIENTO`: duracion * 3

## Cómo ejecutar
1. Coloca todos los archivos en la misma carpeta.
2. Crea los CSV con las cabeceras (ver arriba). `usuarios.csv` debe tener al menos un usuario.
3. Ejecuta

## mejoras futuras
Interfaz web.
