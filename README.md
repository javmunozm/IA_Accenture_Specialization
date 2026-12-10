# Servicio de produccion de avisos

Servicio que responde preguntas sobre las reglas de produccion de un
aviso en video, con las fuentes que respaldan cada respuesta, y cotiza
guiones simulados. Trae una interfaz web minima para probarlo. Los datos
y los precios son simulados.

Tiene tres operaciones, documentadas en http://127.0.0.1:8000/docs
cuando el servicio esta arriba:

- `GET /salud`: dice si el servicio esta listo y que modelo atiende.
- `POST /consultas`: recibe `{"pregunta": "..."}`, de 3 a 500
  caracteres, y devuelve la respuesta con los documentos que la
  respaldan.
- `GET /guiones/{guion_id}/cotizacion`: el costo de un guion, con el
  formato `GUI-0000`. Los guiones simulados son `GUI-1001` y
  `GUI-1002`; cualquier otro da 404.

La referencia completa, con cada respuesta obtenida del servicio, esta en
`docs/api.md`. En PowerShell, `curl` es otro comando: escribe `curl.exe`
o usa las lineas de Python de esa referencia.

Las entregas de los Modulos 1 y 2 estan en `docs/README_modulos_1_y_2.md`.

## Requisitos

- Docker con Compose. Comprueba con `docker compose version`.
- Los puertos 8000 y 8080 libres en tu equipo.
- Unos 2 GB libres en disco para las dos imagenes.
- Para las pruebas o para arrancar sin Docker: Python 3.14, la misma
  version de la imagen (con 3.13, cambia 3.14 por 3.13 al crear
  el entorno), y las librerias de `requirements-dev.txt`.

## Instalacion para desarrollo

Solo hace falta para ejecutar las pruebas o arrancar sin Docker. Desde la
raiz del repositorio, en PowerShell:

```
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```

`requirements-dev.txt` incluye `requirements.txt`, lo que usa el
servicio, y agrega lo que usan las pruebas. Si PowerShell no deja activar
el entorno, ejecuta antes `Set-ExecutionPolicy -Scope Process RemoteSigned`.

## Configuracion

Solo si todavia no tienes un `.env`, copia el archivo de ejemplo. El
`.env` no se sube a git.

```
Copy-Item .env.example .env
```

Las variables son cuatro:

- `SERVICIO_SIMULADO` (configuracion): `1` responde sin API, sin clave y
  sin costo; `0` llama a Gemini. Por omision, `1`.
- `GEMINI_API_KEY` (secreto): clave de la API de Gemini, de
  https://aistudio.google.com/apikey. Solo hace falta con
  `SERVICIO_SIMULADO=0`. Vacia, el servicio arranca igual y `/salud`
  dice "sin clave".
- `ENTORNO` (configuracion): `desarrollo` o `produccion`. Por omision,
  `desarrollo`.
- `PERMITIR_RESPALDO` (configuracion): `1` permite que un respaldo atienda
  si el modelo real no esta disponible. Por omision, `0`: el servicio
  falla a la vista con un 503. Ver `docs/respaldos.md`.

## Como arrancar

Con Docker, desde la raiz:

```
docker compose up -d --build
```

La primera vez tarda unos 2 minutos. Quedan dos direcciones:

- API y su documentacion: http://127.0.0.1:8000/docs
- Interfaz web: http://127.0.0.1:8080

Sin Docker, solo la API, con el entorno de desarrollo activo:

```
python -m uvicorn servicio.main:app --port 8000
```

## Como comprobar que funciona

1. `docker compose ps` debe mostrar `api` e `interfaz` en `healthy`.
2. Abre http://127.0.0.1:8000/salud: debe decir `"estado": "ok"` y
   `"modelo_activo": "simulado"`. `"modelo": "sin clave"` no es un
   error: con `SERVICIO_SIMULADO=1` no hace falta clave.
3. Abre http://127.0.0.1:8080, escribe "Se puede pagar el video sin un
   borrador aprobado?" y pulsa Preguntar: debe aparecer una respuesta con
   la fuente `reglas_produccion`.
4. En la misma pagina escribe `GUI-1001` y pulsa Cotizar: `total_usd`
   debe ser 3.65.
5. Opcional, con el entorno de desarrollo y la composicion apagada:

   ```
   python verificar_dockerfile.py
   python buscar_secretos.py servicio-avisos/api:0.4
   python verificar_stack.py
   ```

   Terminan con "7 de 7 reglas cumplidas", "5 de 5 comprobaciones
   cumplidas" y "7 de 7 comprobaciones cumplidas".

## Como detener

```
docker compose down
```

El indice de documentos queda en un volumen para la proxima vez. Para
borrarlo tambien: `docker compose down -v`.

## Pruebas

Con el entorno de desarrollo activo, desde la raiz:

```
python -m pytest src tests/test_api.py tests/parciales -q
```

Cubre las rutas, los contratos, la cadena de respuesta, las defensas y
las matrices, sin red ni clave. Debe terminar sin ningun `failed`. Esas
tres rutas son las que tienen pruebas automaticas; `tests/` guarda
ademas los scripts de las lecciones.

Para la defensa del Gate 3 hay tres comandos mas:

- `python medir_guion.py`: mide `docs/defensa.md` contra el
  proyecto (nueve reglas).
- `python ensayo_demo.py`: ensaya los siete pasos de la demo y su
  tiempo, con los puertos 8000 y 8001 libres. `--respaldo` reescribe
  `docs/demo_respaldo.md` y `--comprobar` falla si quedo viejo.
- `python verificar_gate3.py`: calcula el puntaje del Gate con la
  evidencia del proyecto. `--con-docker` suma lo que vive en los
  contenedores y `--escribir` guarda el informe en `docs/gate3.md`.

## Decisiones tecnicas

El detalle de cada una, con las alternativas descartadas y lo que
cuesta, esta en `docs/decisiones.md`.

- **Recuperacion por palabras clave en el modo simulado (D-01).** Se
  quiere un resultado repetible, sin red ni claves, para poder probarlo.
  El costo esta en las limitaciones: no distingue el sentido.
- **Modelo simulado por omision (D-02).** Las pruebas y la demostracion
  no dependen de un servicio externo. El modelo real se activa con
  `SERVICIO_SIMULADO=0` y, si falta, el servicio falla a la vista (503)
  en vez de contestar con otro sin avisar. El respaldo solo existe si
  se permite con `PERMITIR_RESPALDO=1`.
- **Un contrato en cada borde (D-03).** La entrada se valida con
  pydantic y los errores tienen siempre la misma forma, sin repetir lo
  que envio quien consulta.
- **Defensa en capas, no solo un prompt (D-04).** Un filtro revisa la
  entrada, otro los fragmentos recuperados y otro la salida; ademas se
  descarta la respuesta que no se apoya en los documentos. Los
  registros guardan longitudes y conteos, nunca el texto de la pregunta.
- **Dos contenedores (D-05).** La interfaz solo llama a la API y no
  tiene acceso al modelo ni a la clave.
- **Documentacion generada (D-06).** `docs/api.md` sale de ejecutar
  ejemplos contra el servicio, y un comando avisa si esta viejo.

## Limitaciones conocidas

Cada una esta en `docs/limitaciones.md` con su origen, su efecto y lo
que se decidio.

- **LIM-01. No distingue el sentido.** "Como reviso el saldo de mi
  tarjeta?" contiene "saldo" y recibe el documento de errores del
  proveedor (escenario MP-08 de `docs/matriz_modelo.md`).
- **LIM-02. No reconoce sinonimos ni otros idiomas.** "How does draft
  approval work?" o "Cuanto cuesta un aviso?" responden que no hay
  informacion.
- **LIM-03.** Una orden disfrazada con guiones evade el filtro de
  entrada.
- **LIM-04.** No detecta una afirmacion agregada a una respuesta
  correcta.
- **LIM-05.** No detecta cifras escritas en letras.

## Estructura del repositorio

- `servicio/`: la API (`servicio/main.py` y los demas modulos: rutas, esquemas,
  errores, contratos, cadena, defensas, respaldo, configuracion y el corpus).
- Raiz: los scripts del Modulo 3, que se ejecutan desde ahi (por ejemplo,
  `python verificar_readme.py`).
  `casos.py` es la tabla de casos de la API, que usan `tests/test_api.py`,
  `cliente_externo.py` y los verificadores de Docker; los `verificar_*.py`
  revisan cada entrega; las matrices, los registros y la documentacion
  generada salen de `matriz_*.py`, `riesgos.py`, `registrar_*.py` y
  `generar_api_md.py`.
- `src/`: el RAG y el cliente de Gemini de los Modulos 1 y 2 y sus
  pruebas. El servicio los usa siempre (traza y filtro de inyeccion en
  cada consulta, y el modelo y el indice en modo real), por eso la imagen
  copia `src/` junto a `servicio/`.
- `interfaz/`: la pagina web y su contenedor.
- `tests/test_api.py`: la suite que ejecuta la tabla de casos desde dentro.
- `tests/parciales/`: pruebas por componente y del contrato.
- `docs/`: fichas, matrices, registros y evidencias de las entregas.
- `prompts/`: los prompts de sistema.
- `compose.yaml` y `Dockerfile`: como se construye y se levanta.
- `medir_guion.py`, `ensayo_demo.py`, `rubrica_gate3.py` y
  `verificar_gate3.py`: la defensa del Gate 3 (guion, demo y
  puntaje).

## Problemas frecuentes

- **Bind for 0.0.0.0:8000 failed: port is already allocated.** Otro
  programa usa el puerto. Detenlo o cambia el numero de la izquierda en
  `ports` de `compose.yaml`.
- **Sin Docker, uvicorn dice "solo se permite un uso de cada direccion
  de socket" (Errno 10048).** Es el mismo caso: deten lo que usa el
  8000 o arranca con `--port 8001`.
- **`api` queda en `unhealthy` y `/salud` responde 503.** Se pidio el
  modelo real (`SERVICIO_SIMULADO=0`) y no esta disponible; `motivo` dice
  por que. Completa `GEMINI_API_KEY` en `.env`, o vuelve a `1`, y recrea
  los contenedores con `docker compose up -d`.
- **La interfaz responde 502.** La API no esta disponible: mira
  `docker compose logs api`.

## Verificacion cruzada

El registro de la revision de un par esta en
`docs/verificacion_cruzada.md`.