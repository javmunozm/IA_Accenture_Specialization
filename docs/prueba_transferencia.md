# Prueba de transferencia

Fecha: 2026-12-06
Lector: Skynet, companera de curso, en Windows 11
Meta: llegar a la primera respuesta en 30 minutos o menos y sin preguntas.
Huella del registro: aa8b9e3ec369

## Pasadas

| Pasada | Minutos | Preguntas al autor | Resultado |
|---|---|---|---|
| 1 | 34 | 2 | no cumple |
| 2 | 19 | 0 | cumple |

## Observaciones

| ID | Pasada | Momento | Que paso | Causa | Arreglo | Estado |
|---|---|---|---|---|---|---|
| T-01 | 1 | Cotizar un guion | Probo GUI-0001, recibio 404 y pregunto que guiones existen. | documentacion | docs/api.md lista los guiones simulados. | resuelta |
| T-02 | 1 | Primera llamada a /salud | Leyo "modelo": "sin clave" y creyo que el servicio estaba mal configurado. | documentacion | docs/api.md explica cada campo de /salud. | resuelta |
| T-03 | 1 | Primera consulta | Copio el curl con -d en PowerShell y el cuerpo llego roto. | entorno | docs/api.md trae la misma peticion con Python. | resuelta |
| T-04 | 1 | Probar el modelo real | Puso SERVICIO_SIMULADO=0 sin clave, recibio 503 y pregunto si el error era suyo. | documentacion | docs/api.md muestra el 503 como ejemplo ejecutado. | resuelta |
| T-05 | 1 | Preguntar en ingles | Escribio "How does draft approval work?" y recibio que no hay informacion. | producto | Se declara como limitacion. | declarada |
| T-06 | 1 | Preguntar con otras palabras | Escribio "Cuanto cuesta un aviso?" y no recibio la estrategia de costos. | producto | Se declara como limitacion. | declarada |
