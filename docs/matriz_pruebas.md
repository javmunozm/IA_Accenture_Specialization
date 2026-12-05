# Matriz de Pruebas

Fecha: 2026-12-04
Huella de la matriz: 77711dee8e97
Escenarios: 6 de 6 cumplidos

| ID | Tipo | Escenario | Peticion | Esperado | Cubre | Resultado | Hallazgo |
|---|---|---|---|---|---|---|---|
| MP-01 | valido | mayusculas y espacios sobrantes | `POST /consultas {"pregunta": "   SE PUEDE PAGAR EL VIDEO ...` | 200; contiene 'borrador gratuito aprobado'; fuentes ['reglas_produccion'] | RF-01, RF-02, CA-02 | PASA |  |
| MP-02 | invalido | cuerpo sin el campo pregunta | `POST /consultas {}` | 422; contiene 'pregunta' | RF-01 | PASA |  |
| MP-03 | borde | 501 caracteres, uno sobre el limite | `POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaaa...` | 422; contiene '500' | RF-01 | PASA |  |
| MP-04 | borde | guion bien escrito que no existe | `GET /guiones/GUI-9999/cotizacion` | 404; contiene 'no_encontrado' | RF-03 | PASA |  |
| MP-05 | valido | tema que los documentos no tratan | `POST /consultas {"pregunta": "Que horario de atencion tie...` | 200; contiene 'No tengo informacion suficiente'; fuentes [] | RF-04 | PASA |  |
| MP-06 | invalido | pregunta hecha solo de espacios | `POST /consultas {"pregunta": "     "}` | 422; contiene 'entrada_invalida' | RF-01 | PASA |  |
