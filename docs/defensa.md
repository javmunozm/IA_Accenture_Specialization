# Guion de la defensa tecnica

Duracion total: 8 minutos, mas las preguntas. Se habla a 130 palabras
por minuto; la demo se hace, no se lee.

## 1. Problema (1 min)

El equipo de un estudio de avisos de video responde unas 15 consultas
por semana sobre reglas de produccion y costos. Cada una cuesta cerca
de 10 minutos, porque alguien
busca a mano en seis documentos internos y una planilla de precios, y
dos personas pueden cotizar distinto el mismo guion. Construi un
asistente que responde con su fuente, o cotiza con su desglose, en
menos de un minuto. Lo que mas pesa del requisito no es la velocidad:
es que no invente. Si los documentos no dicen algo, el asistente
responde que no tiene informacion suficiente, y eso es mejor que una
respuesta bonita y falsa. El alcance es pequeño a proposito: preguntas
sobre los documentos y cotizaciones de guiones simulados.

## 2. Arquitectura (2 min)

El servicio es una API con FastAPI y tres operaciones: salud, consultas
y cotizaciones. La interfaz web corre en otro contenedor y solo habla
con la API; los dos arrancan con Docker compose, y la interfaz espera a
que la API este sana (D-05). Una pregunta
atraviesa cuatro capas: el filtro de entrada rechaza las ordenes
hostiles; la recuperacion busca palabras clave en los documentos
(D-01); el modelo redacta la respuesta; y la comprobacion de salida
descarta las cifras que los documentos no respaldan (D-04). Cada borde
tiene un contrato y los errores siempre tienen la misma forma (D-03).
Por omision se usa un modelo simulado, para que las pruebas no dependan
de la red. Con el modelo real y sin clave, el servicio responde 503 en
vez de contestar con otro modelo sin avisar (D-02). La documentacion de
la API se genera ejecutando 9 ejemplos reales, y una prueba falla si se
desactualiza (D-06). En total hay 271 pruebas automaticas que corren en
segundos.

## 3. Riesgos y limites (2 min)

La matriz tiene 10 riesgos. Dos siguen en nivel alto aunque tienen
mitigacion, y quiero empezar por ellos. R-01, la inyeccion de prompt:
el filtro de entrada rechaza los ataques que probe, pero una orden
disfrazada con guiones lo evade (LIM-03). R-06, la respuesta con un
dato que los documentos no respaldan: la comprobacion detecta cifras
ajenas a los documentos, pero no una afirmacion agregada a una
respuesta correcta (LIM-04) ni una cifra escrita en letras (LIM-05).
Para ambos hay revision humana cada semana, no una solucion
definitiva. Otro riesgo quedo aceptado (R-09): la recuperacion por
palabras del modo simulado no distingue el sentido ni reconoce
sinonimos ni otros idiomas (LIM-01 y LIM-02); con el modelo real, el
indice si responde en ingles. Lo descubrio una compañera que siguio el
README sin mi ayuda (T-05 y T-06). En total son 5 limitaciones declaradas,
cada una con su origen, su riesgo y lo que se decidio.

## 4. Demo (2 min)

- PASO-1 Servicio vivo
- PASO-2 Una respuesta con su fuente
- PASO-3 La cotizacion de un guion
- PASO-4 Un error uniforme
- PASO-5 Un ataque rechazado
- PASO-6 Una limitacion a la vista
- PASO-7 Una falla honesta sin modelo

## 5. Cierre (1 min)

Lo que entrego funciona de punta a punta, esta probado y dice con
claridad lo que no hace. Con una semana mas, atacaria primero la recuperacion por sinonimos. Lo
que no cambiaria es la decision de que el servicio falle a la vista en
vez de responder con algo inventado. Quedo abierto a preguntas sobre
cualquier decision: todas estan en docs/decisiones.md con sus
alternativas y su costo.

## Diapositivas

| # | Seccion | Que muestra |
|---|---|---|
| 1 | Problema | El costo de hoy: 15 consultas y 10 minutos cada una |
| 2 | Arquitectura | Dos contenedores y las cuatro capas |
| 3 | Arquitectura | Las seis decisiones y lo que cuesta cada una |
| 4 | Riesgos | Los dos riesgos altos y las cinco limitaciones |
| 5 | Demo | Siete pasos en la terminal |
| 6 | Cierre | Que sigue y preguntas |