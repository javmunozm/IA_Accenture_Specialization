# Componentes de respaldo

| Pieza incompleta | Respaldo | Mismo contrato | Como se activa | Como se ve | Condicion de retiro |
|---|---|---|---|---|---|
| Modelo real (Gemini), cuando falta la clave o se acaba la cuota | ModeloRespaldo en servicio/respaldo.py | generar(prompt) devuelve un texto; sin contexto responde SIN_INFORMACION | SERVICIO_SIMULADO=0, sin GEMINI_API_KEY y con PERMITIR_RESPALDO=1 | modelo_activo: respaldo en /salud y en el registro | Hay clave con cuota y las tres pruebas de contrato del modelo real pasan con PROBAR_REAL=1 |

Reglas de este proyecto:

- El respaldo nunca se activa solo: sin PERMITIR_RESPALDO=1, un modelo real
  no disponible produce un error 503 a la vista.
- Toda ejecucion que use el respaldo lo declara en su registro.
- El respaldo se retira cuando se cumple la condicion de la tabla.