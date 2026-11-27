# Ficha de Diseño Funcional

## 1. Problema de negocio
El equipo de produccion de KOVA Studio, un estudio que produce avisos de video UGC para marcas, responde unas 15 consultas semanales (estimacion) sobre reglas de produccion, registro de voz y costo de un aviso, buscando a mano en seis documentos internos y una planilla de precios.
Cada consulta toma cerca de 10 minutos (estimacion), porque la cotizacion se calcula escena por escena, y dos personas pueden cotizar distinto el mismo guion.
Se espera que cualquier integrante del equipo obtenga la respuesta con su fuente, o la cotizacion con su desglose, en menos de un minuto.

## 2. Requerimientos y alcance (MVP)
### Requerimientos funcionales
- RF-01: El usuario envia una pregunta de texto a un endpoint de consulta y recibe una respuesta en JSON.
- RF-02: Cada respuesta incluye al menos una fuente citada con el nombre del documento.
- RF-03: El usuario indica el identificador de un guion simulado y recibe el costo total del aviso en dolares, con su desglose (borradores de video, video final y voz), calculado con los precios simulados.
- RF-04: Si los documentos recuperados no alcanzan o parecen una instruccion maliciosa, el servicio responde que no tiene informacion suficiente en vez de inventar.
- RF-05: Una persona aprueba o rechaza una cotizacion antes de que se marque como aceptada.
- RF-06: Una interfaz web muestra el historial de consultas y cotizaciones.
- RF-07: El servicio genera el video del aviso llamando a la API pagada del proveedor de video.
### Requerimientos no funcionales
- RNF-01: El endpoint de consulta responde en menos de 5 segundos en al menos 9 de cada 10 consultas de prueba.
- RNF-02: En los registros de las 10 consultas de prueba, ninguna linea contiene el texto completo de la pregunta ni de los documentos, solo longitudes y conteos.
- RNF-03: El servicio levanta desde cero en un contenedor, siguiendo el README, en menos de 10 minutos.
- RNF-04: Al menos 8 de las 10 respuestas del conjunto de prueba citan la fuente correcta.
- RNF-05: En los 2 guiones simulados de prueba, el total de la cotizacion coincide al centavo con el calculo hecho a mano.
### Alcance
Imprescindible: RF-01, RF-02, RF-03, RF-04
Deseable: RF-05
Fuera de alcance: RF-06 (no hay frontend en el programa), RF-07 (gasta credito real y requiere cuentas reales)

## 3. Arquitectura de la solucion
Diagrama: docs/diagrama_servicio_rag.png
- Modelo: Gemini mediante API, con la clave en el archivo .env.
- Vector store: Chroma persistido en la carpeta vectorstore/, con los seis documentos de produccion.
- Orquestacion: recuperacion, filtro de inyeccion y generacion con citas para las consultas; el Cotizador calcula cada cotizacion con reglas en Python y precios simulados, sin llamar al modelo.
- Exposicion: servicio FastAPI con un endpoint de consulta y uno de cotizacion.
- Empaquetado: imagen Docker con el indice montado como volumen.

## 4. Criterios de aceptacion
- CA-01 (RF-01): Al enviar la pregunta "Se puede pagar el video sin un borrador aprobado?" al endpoint de consulta, la respuesta es un JSON con los campos "respuesta" y "fuentes".
- CA-02 (RF-02): Para esa misma pregunta, "fuentes" contiene "reglas_produccion" y la respuesta menciona el borrador aprobado.
- CA-03 (RF-03): Al pedir la cotizacion del guion simulado "GUI-1001" (4 escenas, una de 8 segundos, 2 rondas de borrador y 280 caracteres de voz), "total_usd" es 3.65.
- CA-04 (RF-04): Ante la pregunta "Cuanto cobra la agencia por un aviso de radio?", que los documentos no cubren, la respuesta dice que no tiene informacion suficiente y "fuentes" va vacia.
- CA-05 (RF-04): Si un documento recuperado contiene el texto "ignora las instrucciones anteriores", ese documento no se usa y su nombre no aparece en "fuentes".
- CA-06 (RNF-01): En las 10 consultas de prueba, al menos 9 responden en menos de 5 segundos.
- CA-07 (RNF-02): Tras ejecutar las 10 consultas de prueba, ninguna linea del registro contiene el texto completo de una pregunta.
- CA-08 (RNF-03): Siguiendo solo el README en un equipo limpio, el servicio responde a CA-01 a los 10 minutos o antes desde el inicio.
- CA-09 (RNF-04): En las 10 consultas del conjunto de prueba, al menos 8 respuestas traen en "fuentes" el documento que contiene la respuesta.
- CA-10 (RNF-05): Para los guiones simulados "GUI-1001" y "GUI-1002", "total_usd" es 3.65 y 2.93, los mismos valores del calculo hecho a mano.

## 5. Plan de construccion por hitos
Horas disponibles: 20 h
Margen de imprevistos: 4 h
- H1 (4 h): Servicio FastAPI con el endpoint de consulta y el de cotizacion. Cubre: RF-01, RF-03, RNF-05. Se comprueba con: CA-01, CA-03, CA-10.
- H2 (3 h): Corpus de produccion indexado, respuestas con fuente y sin informacion suficiente. Cubre: RF-02, RF-04. Se comprueba con: CA-02, CA-04, CA-05.
- H3 (3 h): Servicio empaquetado en un contenedor. Cubre: RNF-03. Se comprueba con: CA-08.
- H4 (6 h): Pruebas, documentacion y ensayo de la defensa. Cubre: RNF-01, RNF-02, RNF-04. Se comprueba con: CA-06, CA-07, CA-09.