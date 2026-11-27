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
[PENDIENTE: se completa en el Bloque 34]

## 5. Plan de construccion por hitos
[PENDIENTE: se completa en el Bloque 34]