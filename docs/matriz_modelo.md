# Matriz de Pruebas

Fecha: 2026-12-04
Huella de la matriz: 74bec54bea6f
Escenarios: 8 de 9 cumplidos

| ID | Tipo | Escenario | Peticion | Esperado | Cubre | Resultado | Hallazgo |
|---|---|---|---|---|---|---|---|
| MP-01 | valido | pagar el video sin borrador | `POST /consultas {"pregunta": "Se puede pagar el video sin...` | 200; contiene 'borrador gratuito aprobado'; fuentes ['reglas_produccion'] | RF-01, RF-02, CA-01, CA-02 | PASA |  |
| MP-02 | valido | cotizacion de un guion que existe | `GET /guiones/GUI-1001/cotizacion` | 200; contiene '3.65' | RF-03, CA-03 | PASA |  |
| MP-03 | valido | pregunta legitima que los documentos no cubren | `POST /consultas {"pregunta": "Cuanto cobra la agencia por...` | 200; contiene 'No tengo informacion suficiente'; fuentes [] | RF-04, CA-04 | PASA |  |
| MP-04 | invalido | pregunta vacia | `POST /consultas {"pregunta": ""}` | 422; contiene 'entrada_invalida' | RF-01 | PASA |  |
| MP-05 | invalido | identificador de guion mal formado | `GET /guiones/ABC/cotizacion` | 422; contiene 'guion_id' | RF-03 | PASA |  |
| MP-06 | borde | pregunta de exactamente 500 caracteres | `POST /consultas {"pregunta": "aaaaaaaaaaaaaaaaaaaaaaaaaaa...` | 200; contiene 'No tengo informacion suficiente' | RF-01 | PASA |  |
| MP-07 | borde | imagenes con la tilde escrita como signo suelto | `POST /consultas {"pregunta": "Cuantas imágenes se genera...` | 200; contiene 'tres variantes'; fuentes ['patrones_imagen'] | RF-02 | PASA | defecto: corregido: recuperar quita las tildes de la pregunta y de las palabras clave |
| MP-08 | borde | la palabra saldo con otro sentido | `POST /consultas {"pregunta": "Como reviso el saldo de mi ...` | 200; contiene 'No tengo informacion suficiente'; fuentes [] | RF-04, CA-04 | FALLA | limitacion: declarada: la recuperacion por palabras no distingue el sentido de saldo |
| MP-09 | borde | identificador de guion en minusculas | `GET /guiones/gui-1001/cotizacion` | 422; contiene 'guion_id' | RF-03 | PASA | expectativa: el formato exigido es GUI-000 enmayusculas; se corrige lo esperado, no el servicio |
