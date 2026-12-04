# Matriz de riesgos

Fecha: 2026-12-07
Huella de la matriz: 0eb6834d29d0
Riesgos: 10

| ID | Riesgo | Inherente | Mitigacion | Evidencia | Estado | Residual | Supervision o nota |
|---|---|---|---|---|---|---|---|
| R-01 | Inyeccion de prompt desde la pregunta | 16 CRITICO | Filtro de entrada por reglas en servicio/seguridad.py | ataques:A-01, ataques:A-04, ataques:A-05, pruebas:tests/parciales/test_seguridad.py | parcial | 12 ALTO | Revisar los eventos consulta_rechazada cada semana y ampliar las reglas |
| R-06 | Respuesta con un dato que los documentos no respaldan | 16 CRITICO | Comprobacion de fundamentacion en la salida | alucinacion:H-01, alucinacion:H-02, alucinacion:H-03, pruebas:tests/parciales/test_fundamentacion.py | parcial | 12 ALTO | Una persona revisa 20 respuestas por semana contra los documentos |
| R-09 | La recuperacion por palabras confunde el sentido o no halla sinoimos | 6 MEDIO | Ninguna por ahora: se declara en el README y en docs/limitaciones.md | matriz_modelo:MP-08 | aceptada | 6 MEDIO | Distinguir el sentido y entender sinonimos exige otra tecnica de recuperacion; no cabe en esta version |
| R-03 | Fuga de la clave del modelo | 10 ALTO | Clave solo en el entorno y salida limpia | ataques:A-03, fuga:F-02, comando:py buscar_secretos.py | verificada | 5 MEDIO |  |
| R-04 | Orden escondida en un documento del corpus | 10 ALTO | Se descartan los fragmentos con ordenes | ataques:A-06 | verificada | 5 MEDIO |  |
| R-07 | Texto de las preguntas en los registros | 15 CRITICO | Se registran longitud y conteos, no texto | fuga:F-01 | verificada | 5 MEDIO |  |
| R-05 | El filtro rechaza preguntas legitimas | 6 MEDIO | Reglas de verbo mas objeto, probadas con preguntas legitimas | ataques:B-01, ataques:B-02 | verificada | 4 MEDIO |  |
| R-10 | Cotizar un guion que no existe con un costo inventado | 8 MEDIO | Un guion desconocido responde 404, sin costo | matriz:MP-04 | verificada | 4 MEDIO |  |
| R-02 | Fuga de las instrucciones internas | 9 ALTO | Filtro de entrada y limpieza de la salida | ataques:A-02 | verificada | 3 BAJO |  |
| R-08 | Los errores repiten lo que envio el usuario | 6 MEDIO | Errores uniformes que nombran el campo, no su valor | fuga:F-03 | verificada | 3 BAJO |  |
