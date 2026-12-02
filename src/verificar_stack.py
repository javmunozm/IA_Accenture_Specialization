import json
import os
import subprocess
import sys

import httpx2

from src.casos_api import CASOS, ejecutar_caso

API = "http://127.0.0.1:8000"
INTERFAZ = "http://127.0.0.1:8080"
PREGUNTA = "Se puede pagar el video sin un borrador aprobado?"
AMBIENTE = {**os.environ, "SERVICIO_SIMULADO": "1"}


def compose(*args):
    r = subprocess.run(  # noqa: PLW1510
        ["docker", "compose", *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=AMBIENTE,
    )
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def ultima_linea(texto):
    lineas = [ln for ln in texto.splitlines() if ln.strip()]
    return lineas[-1][:150] if lineas else "sin mensaje"


def configuracion_valida():
    codigo, salida, errores = compose("config", "--quiet")
    if codigo != 0:
        return False, ultima_linea(salida + "\n" + errores)
    return True, "compose.yaml es valido"


def arranca():
    codigo, salida, errores = compose(
        "up", "-d", "--build", "--wait", "--wait-timeout", "120"
    )
    if codigo != 0:
        return False, ultima_linea(salida + "\n" + errores)
    return True, "docker compose up --wait termino sin errores"


def servicios_sanos():
    _, salida, _ = compose("ps", "--format", "json")
    filas = [json.loads(ln) for ln in salida.splitlines() if ln]
    estados = {f["Service"]: f["Health"] or f["State"] for f in filas}
    ok = bool(estados) and set(estados.values()) == {"healthy"}
    return ok, f"servicios: {estados}"


def api_responde():
    r = httpx2.get(API + "/salud", timeout=5)
    return r.status_code == 200, f"GET {API}/salud -> {r.json()}"


def interfaz_llega_a_api():
    r = httpx2.get(
        INTERFAZ + "/preguntar", params={"texto": PREGUNTA}, timeout=60
    )
    ok = r.status_code == 200 and "fuentes" in r.json()
    return ok, f"estado {r.status_code}: {r.text[:60]}"


def casos_pasan():
    with httpx2.Client(base_url=API, timeout=30) as cliente:
        resultados = [ejecutar_caso(cliente, c) for c in CASOS]
    bien = sum(1 for ok, _, _ in resultados if ok)
    return bien == len(CASOS), f"{bien} de {len(CASOS)} casos en la API"


def baja_limpia():
    compose("down")
    _, restantes, _ = compose("ps", "-q")
    return restantes == "", "no queda ningun contenedor del proyecto"


COMPROBACIONES = [
    ("STK-1", "compose.yaml valido", configuracion_valida),
    ("STK-2", "los servicios arrancan", arranca),
    ("STK-3", "todos los servicios sanos", servicios_sanos),
    ("STK-4", "la API responde", api_responde),
    ("STK-5", "la interfaz llega a la API", interfaz_llega_a_api),
    ("STK-6", "la tabla de casos pasa", casos_pasan),
    ("STK-7", "se apaga sin dejar restos", baja_limpia),
]


def ejecutar():
    cumplidas = 0
    try:
        for i, (id_, descripcion, prueba) in enumerate(COMPROBACIONES):
            try:
                ok, evidencia = prueba()
            except Exception as error:  # noqa: BLE001
                ok, evidencia = False, f"error: {error!r}"
            estado = "PASA " if ok else "FALLA"
            print(f"{estado} {id_} {descripcion} -> {evidencia}")
            cumplidas += 1 if ok else 0
            if i <= 1 and not ok:
                break
    finally:
        compose("down")
    total = len(COMPROBACIONES)
    print(f"\n{cumplidas} de {total} comprobaciones cumplidas")
    return cumplidas == total


if __name__ == "__main__":
    sys.exit(0 if ejecutar() else 1)