# Decisiones de arquitectura

Cada decision dice que se decidio, por que, que se descarto y que
cuesta. El README las resume; aqui esta el detalle.

## D-01 Recuperacion por palabras clave en el modo simulado

- **Estado:** vigente
- **Contexto:** Las pruebas y la demostracion deben dar resultados
  repetibles, sin red ni claves.
- **Decision:** Con SERVICIO_SIMULADO=1 se recuperan los documentos
  cuyas palabras clave, comparadas sin tildes ni mayusculas, estan en
  la pregunta. El indice vectorial de Chroma solo se usa con el modelo
  real.
- **Alternativas descartadas:** Embeddings tambien en el modo
  simulado: exigen un modelo y una red que las pruebas no deben
  necesitar. Busqueda de texto completo: sigue sin entender el sentido
  y agrega una dependencia.
- **Costo:** En el modo simulado no distingue el sentido ni reconoce
  sinonimos ni otros idiomas. Lo declaran LIM-01 y LIM-02.

## D-02 Modelo simulado por omision, y falla a la vista

- **Estado:** vigente
- **Contexto:** Las pruebas y las demostraciones no pueden depender de
  un servicio externo, y un modelo caido no debe contestar con otro
  sin avisar.
- **Decision:** SERVICIO_SIMULADO vale 1 por omision. Con
  SERVICIO_SIMULADO=0 y sin modelo disponible, el servicio responde
  503. El respaldo solo actua si PERMITIR_RESPALDO=1, y /salud dice
  cual atiende.
- **Alternativas descartadas:** Caer siempre al simulado: oculta
  fallos y entrega respuestas que nadie pidio. Exigir siempre el modelo
  real: impide ejecutar el proyecto sin clave.
- **Costo:** Quien pide el modelo real y no lo tiene recibe un error en
  vez de una respuesta, como muestra el ejemplo E-09 de docs/api.md.

## D-03 Un contrato en cada borde y errores uniformes

- **Estado:** vigente
- **Contexto:** La entrada del usuario no es de fiar y los componentes
  de la cadena deben fallar de forma que se pueda diagnosticar.
- **Decision:** pydantic valida la pregunta y el identificador del
  guion; cada componente de la cadena valida lo que recibe y lo que
  devuelve; todos los errores tienen codigo, mensaje y campos, y no
  repiten lo que envio el usuario.
- **Alternativas descartadas:** Validar solo en la ruta: un componente
  defectuoso pasaria datos malos al siguiente. Mensajes de error
  libres: cada ruta fallaria distinto y los clientes no podrian
  depender de ellos.
- **Costo:** Mas codigo en cada componente, y mensajes de pydantic en
  ingles, como se ve en el ejemplo E-04 de docs/api.md.

## D-04 Defensa en capas, no solo un prompt

- **Estado:** vigente
- **Contexto:** Un filtro unico se evade, y una instruccion en el
  prompt no obliga al modelo.
- **Decision:** Un filtro revisa la entrada, otro los fragmentos
  recuperados y otro la salida; ademas se descarta la respuesta que no
  se apoya en los documentos. Los registros guardan longitudes y
  conteos, nunca el texto de la pregunta.
- **Alternativas descartadas:** Solo instrucciones en el prompt: el
  modelo puede ignorarlas. Solo un filtro de entrada: una orden
  escondida en un fragmento lo atraviesa.
- **Costo:** Las reglas leen palabras y no ven una orden disfrazada ni
  una afirmacion sutil. Lo declaran LIM-03, LIM-04 y LIM-05, con
  revision manual semanal.

## D-05 Dos contenedores: API e interfaz

- **Estado:** vigente
- **Contexto:** La interfaz es una pieza de demostracion y no debe
  poder tocar el modelo ni la clave.
- **Decision:** api e interfaz son dos servicios de compose.yaml. La
  interfaz solo llama a la API por la red interna.
- **Alternativas descartadas:** Una sola imagen con todo: la interfaz
  heredaria el acceso a la clave. Una pagina estatica servida por la
  API: no ejercita la red entre servicios.
- **Costo:** Dos imagenes que mantener, y un arranque que debe esperar
  a que la API este sana.

## D-06 La documentacion de la API se genera y se comprueba

- **Estado:** vigente
- **Contexto:** Un documento escrito a mano se desactualiza sin que
  nadie lo note.
- **Decision:** docs/api.md se genera ejecutando ejemplos contra el
  servicio, y py generar_api_md.py --comprobar avisa si esta viejo.
- **Alternativas descartadas:** Escribirlo a mano. Usar solo /docs de
  FastAPI: no explica los casos, los errores ni los guiones de ejemplo.
- **Costo:** Cada operacion nueva exige al menos un ejemplo, y lo que
  no sale del contrato, como los campos de /salud, se escribe a mano en
  ejemplos_api.py.