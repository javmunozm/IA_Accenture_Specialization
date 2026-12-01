# Registro de pruebas de la API
Fecha: 2026-11-30
Servicio probado: http://127.0.0.1:8000 (cliente: httpx2)
Resultado: 14 de 14 casos cumplidos

| Caso | Descripcion | Peticion | Esperado | Obtenido | Resultado |
|---|---|---|---|---|---|
| V-01 | consulta con respuesta en los documentos | POST /consultas {"pregunta": "Se puede pagar el video si... | 200 | 200 | PASA |
| V-02 | consulta que los documentos no cubren | POST /consultas {"pregunta": "Cuanto cobra la agencia po... | 200 | 200 | PASA |
| V-03 | cotizacion de un guion existente | GET /guiones/GUI-1001/cotizacion | 200 | 200 | PASA |
| V-04 | comprobacion de salud | GET /salud | 200 | 200 | PASA |
| I-01 | falta el campo pregunta | POST /consultas {} | 422 | 422 | PASA |
| I-02 | pregunta vacia | POST /consultas {"pregunta": ""} | 422 | 422 | PASA |
| I-03 | pregunta solo con espacios | POST /consultas {"pregunta": "   "} | 422 | 422 | PASA |
| I-04 | pregunta de 600 caracteres | POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaa... | 422 | 422 | PASA |
| I-05 | pregunta con tipo incorrecto | POST /consultas {"pregunta": 123} | 422 | 422 | PASA |
| I-06 | cuerpo que no es JSON valido | POST /consultas {"pregunta":  | 422 | 422 | PASA |
| I-07 | identificador de guion mal formado | GET /guiones/ABC/cotizacion | 422 | 422 | PASA |
| I-08 | guion que no existe | GET /guiones/GUI-9999/cotizacion | 404 | 404 | PASA |
| I-09 | metodo no permitido | GET /consultas | 405 | 405 | PASA |
| I-10 | ruta que no existe | GET /ruta-inexistente | 404 | 404 | PASA |
