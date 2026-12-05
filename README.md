# Servicio de produccion de avisos

Servicio que responde preguntas sobre las reglas de produccion de un
aviso en video, con las fuentes que respaldan cada respuesta, y cotiza
guiones simulados. Trae una interfaz web minima para probarlo. Los datos
y los precios son simulados.

Punto de entrada: levanta todo con un comando (seccion "Cómo arrancar") y
compruebalo con la seccion "Cómo comprobar que funciona". Las entregas de
los Modulos 1 y 2 estan en `docs/README_modulos_1_y_2.md`.

## Requisitos

- Docker con Compose. Comprueba con `docker compose version`.
- Los puertos 8000 y 8080 libres en tu equipo.
- Unos 2 GB libres en disco para las dos imagenes.
- Opcional, para los verificadores: Python 3.13 o 3.14 y las librerias de
  `requirements-dev.txt`.

## Configuración

Solo si todavia no tienes un `.env`, copia el archivo de ejemplo. El
`.env` no se sube a git.

    cp .env.example .env

En Windows PowerShell el comando es el mismo. Las variables son cuatro:

- `SERVICIO_SIMULADO` (configuracion): `1` responde sin API, sin clave y
  sin costo; `0` llama a Gemini. Por omision, `1`.
- `GEMINI_API_KEY` (secreto): clave de la API de Gemini, de
  https://aistudio.google.com/apikey. Solo hace falta con
  `SERVICIO_SIMULADO=0`. Vacia, el servicio arranca igual.
- `ENTORNO` (configuracion): `desarrollo` o `produccion`. Por omision,
  `desarrollo`.
- `PERMITIR_RESPALDO` (configuracion): `1` permite que un respaldo atienda
  si el modelo real no esta disponible. Por omision, `0`: el servicio
  falla a la vista. Ver `docs/respaldos.md`.


## Cómo arrancar

    docker compose up -d --build

La primera vez tarda unos 2 minutos (descarga la imagen base e instala
las librerias). Cuando termine, la solucion queda en estas direcciones:

- API y su documentacion: http://127.0.0.1:8000/docs
- Interfaz web: http://127.0.0.1:8080

## Cómo comprobar que funciona

1. `docker compose ps` debe mostrar `api` e `interfaz` en `healthy`.
2. Abre http://127.0.0.1:8000/salud: debe decir `"modelo_activo":"simulado"`.
3. Abre http://127.0.0.1:8080, escribe "Se puede pagar el video sin un
   borrador aprobado?" y pulsa Preguntar: debe aparecer una respuesta con
   la fuente `reglas_produccion`.
4. En la misma pagina escribe `GUI-1001` y pulsa Cotizar: `total_usd`
   debe ser 3.65.
5. Opcional, con Python: instala `requirements-dev.txt` en un entorno
   virtual y ejecuta los verificadores desde la raiz. Antes, apaga la
   composicion.

       python -m src.verificar_dockerfile
       python -m src.buscar_secretos servicio-avisos/api:0.4
       python -m src.verificar_stack

   Terminan con "7 de 7 reglas cumplidas", "5 de 5 comprobaciones
   cumplidas" y "7 de 7 comprobaciones cumplidas".

## Cómo detener

    docker compose down

El indice de documentos queda en un volumen para la proxima vez. Para
borrarlo tambien: `docker compose down -v`.

## Problemas frecuentes

- **Bind for 0.0.0.0:8000 failed: port is already allocated.** Otro
  programa usa el puerto. Detenlo o cambia el numero de la izquierda en
  `ports` de `compose.yaml`.
- **`api` queda en `unhealthy` y `/salud` responde 503.** Se pidio el
  modelo real (`SERVICIO_SIMULADO=0`) y no esta disponible; `motivo` dice
  por que. Completa `GEMINI_API_KEY` en `.env`, o vuelve a `1`, y recrea
  los contenedores con `docker compose up -d`.
- **La interfaz responde 502.** La API no esta disponible: mira
  `docker compose logs api`.

## Limitaciones conocidas

- **La recuperacion por palabras no distingue el sentido.** Una
  pregunta como "Como reviso el saldo de mi tarjeta?" contiene "saldo"
  y recibe el documento de errores del proveedor. Escenario MP-08 de
  `docs/matriz_modelo.md`, clasificado como limitacion.

## Verificacion cruzada

El registro de la revision de un par esta en
`docs/verificacion_cruzada.md`.