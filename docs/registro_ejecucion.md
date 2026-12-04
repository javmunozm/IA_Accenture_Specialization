# Registro de ejecucion

<!-- AUTO:INICIO -->
## Ejecucion

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-04 02:59:58 |
| Commit del código | 4683eab (sin cambios) |
| Python | 3.14.10 |
| Imagenes | servicio-avisos/api:0.3 (healthy), servicio-avisos/interfaz:0.1 (healthy) |

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| Interfaz web | real | contenedor servicio-avisos/interfaz |
| API | real | contenedor servicio-avisos/api |
| Recuperacion | simulado | corpus en memoria (api_cadena.py) |
| Modelo | simulado | ModeloSimulado, sin red ni clave |
| Guiones y precios | simulado | GUIONES y PRECIOS en api_logica.py |

## Resultados

- Escenarios: 14 de 14 cumplidos (por la interfaz).
- Pruebas automáticas: 158 pasan, 0 fallan.
- Ajustes: 4 iteraciones, 3 conservadas (ver docs/bitacora_ajustes.md).

| Escenario | Categoria | Resultado |
|---|---|---|
| E-01 | frecuente | pasa |
| E-02 | frecuente | pasa |
| E-03 | variante | pasa |
| E-04 | variante | pasa |
| E-05 | variante | pasa |
| E-06 | variante | pasa |
| E-07 | compuesta | pasa |
| E-08 | fuera de alcance | pasa |
| E-09 | fuera de alcance | pasa |
| E-10 | sin mezcla | pasa |
| E-11 | error esperado | pasa |
| E-12 | error esperado | pasa |
| E-13 | control | pasa |
| E-14 | control | pasa |
<!-- AUTO:FIN -->

## Qué se observó

La primera consulta tarda mas de 130ms por que la api carga las librerias, las demas en menos de 30ms.

## Qué no se probó

No se probo con gemini, son modelos simulado.

## Siguiente paso

Seguir mejorando y ejectuar los mismos escenarios en el modelo real.
