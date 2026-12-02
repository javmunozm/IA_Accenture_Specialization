import json
import os
import urllib.error
import urllib.parse
import urllib.request

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse

API_URL = os.environ.get("API_URL", "http://api:8000")
ESPERA_SEGUNDOS = 60
app = FastAPI(title="Interfaz del servicio de avisos")

PAGINA = """<!doctype html>
<html lang="es">
<meta charset="utf-8">
<title>Produccion de avisos</title>
<h1>Produccion de avisos</h1>
<p>
<input id="q" size="50" placeholder="Escribe tu pregunta">
<button onclick="pedir('/preguntar?texto=', 'q')">Preguntar</button>
</p>
<p>
<input id="g" size="50" placeholder="Guion, por ejemplo GUI-1001">
<button onclick="pedir('/cotizar?guion_id=', 'g')">Cotizar</button>
</p>
<pre id="r"></pre>
<script>
async function pedir(ruta, campo) {
  const valor = document.getElementById(campo).value;
  const r = await fetch(ruta + encodeURIComponent(valor));
  document.getElementById("r").textContent =
    JSON.stringify(await r.json(), null, 2);
}
</script>
</html>"""


def llamar_api(ruta, datos=None):
    """Devuelve lo que contesto la API, incluidos sus errores."""
    cuerpo = None if datos is None else json.dumps(datos).encode()
    peticion = urllib.request.Request(
        API_URL + ruta,
        data=cuerpo,
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(peticion, timeout=ESPERA_SEGUNDOS) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return JSONResponse(json.loads(e.read()), status_code=e.code)
    except OSError:
        return JSONResponse(
            {
                "codigo": "api_no_disponible",
                "mensaje": "No se pudo contactar a la API.",
            },
            status_code=502,
        )


@app.get("/", response_class=HTMLResponse)
def inicio():
    return PAGINA


@app.get("/salud")
def salud():
    return {"estado": "ok", "api": API_URL}


@app.get("/preguntar")
def preguntar(texto: str):
    return llamar_api("/consultas", {"pregunta": texto})


@app.get("/cotizar")
def cotizar(guion_id: str):
    ruta = urllib.parse.quote(guion_id, safe="")
    return llamar_api(f"/guiones/{ruta}/cotizacion")