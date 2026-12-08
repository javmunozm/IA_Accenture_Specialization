# Registro de ejecucion

<!-- AUTO:INICIO -->
## Ejecucion

| Campo | Valor |
|---|---|
| Fecha (UTC) | 2026-12-08 22:29:25 |
| Commit del código | a7ea5dd (sin cambios) |
| Python | 3.14.10 |
| Imagenes | servicio-avisos/api:0.4 (healthy), servicio-avisos/interfaz:0.1 (healthy) |

## Componentes

| Componente | Modo | Detalle |
|---|---|---|
| Interfaz web | real | contenedor servicio-avisos/interfaz |
| API | real | contenedor servicio-avisos/api |
| Guiones y precios | simulado | GUIONES y PRECIOS en servicio/logica.py |
| Recuperacion | real | indice de Chroma |
| Modelo | real | modelo real de Gemini |

## Resultados

- Escenarios: 12 de 14 cumplidos (por la interfaz).
- Pruebas automáticas: 232 pasan, 0 fallan.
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
| E-10 | sin mezcla | falta 'despues de aprobar el guion'; fuentes [], se esperaba ['guia_voz'] |
| E-11 | error esperado | pasa |
| E-12 | error esperado | pasa |
| E-13 | control | falta 'El orden es fijo' |
| E-14 | control | pasa |
<!-- AUTO:FIN -->

## Qué se observó

La primera consulta tarda mas de 130ms porque la api carga las librerias, las demas en menos de 30ms.

## Qué no se probó

El modelo real, esta ejecucion corrio con el componente de respaldo del modelo, las 14 respuestas no demuestran como se comporta Gemini.

## Siguiente paso

Correr tres veces cada escenario de consulta con el modelo real y anotar la proporcion que cumple.
