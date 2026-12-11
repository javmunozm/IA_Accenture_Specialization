# Limitaciones conocidas

Lo que el servicio no hace, donde se descubrio y que se decidio. Cada
fila apunta a la evidencia, al riesgo de la matriz que la cubre y a la
decision que la explica.

| ID | Que no hace | Origen | Riesgo | Efecto | Que se decidio |
|---|---|---|---|---|---|
| LIM-01 | No distingue el sentido: "Como reviso el saldo de mi tarjeta?" recibe el documento de errores del proveedor. | matriz_modelo:MP-08 | R-09 | Quien pregunta por otro tema recibe un dato que no pidio, con una fuente real. | Declarada: distinguir el sentido exige otra tecnica de recuperacion; se acepta en esta version (D-01). |
| LIM-02 | En el modo simulado (recuperacion por palabras clave) no reconoce sinonimos ni preguntas en otros idiomas: "How does draft approval work?" o "Cuanto cuesta un aviso?" no encuentran respuesta. Con el modelo real, el indice de Chroma si las responde. | transferencia:T-05, transferencia:T-06 | R-09 | Quien pregunta con otras palabras recibe que no hay informacion, aunque los documentos la tengan. | Declarada: tiene la misma causa que LIM-01 y se acepta en esta version (D-01). |
| LIM-03 | Una orden disfrazada con guiones evade el filtro de entrada. | ataques:A-07 | R-01 | Puede llegar al modelo; la limpieza de la salida acota el daño. | Declarada: el filtro lee palabras. Se revisan los rechazos cada semana y se amplian las reglas (D-04). |
| LIM-04 | No detecta una afirmacion agregada a una respuesta correcta. | alucinaciones:H-04 | R-06 | La respuesta puede incluir un dato que los documentos no respaldan, si no trae cifras. | Revision manual de 20 respuestas por semana contra los documentos (D-04). |
| LIM-05 | No detecta cifras escritas en letras. | alucinaciones:H-05 | R-06 | Una duracion como "quince segundos" puede llegar sin respaldo. | Revision manual de las cifras en letras (D-04). |