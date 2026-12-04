import datetime
import json
import os
import platform
import re
import subprocess
import sys
from pathlib import Path

import httpx2

import ejecutar_escenarios as ee
from buscar_secretos import ASIGNACION, CLAVE_GOOGLE

REGISTRO = Path("docs/registro_ejecucion.md")
BITACORA = Path("docs/bitacora_ajustes.md")
INICIO = "<!-- AUTO:INICIO -->"
FIN = "<!-- AUTO:FIN -->"


COMPONENTES = [
    (
        "Interfaz web",
        "real",
        "contenedor servicio-avisos/interfaz",
    ),
    ("API", "real", "contenedor servicio-avisos/api"),
    #("Recuperacion", "simulado", "corpus en memoria (servicio/cadena.py)"),
    #("Modelo", "simulado", "ModeloSimulado, sin red ni clave"),
    ("Guiones y precios", "simulado", "GUIONES y PRECIOS en servicio/logica.py"),
]


DETALLE_MODELO = {
    "simulado": "ModeloSimulado, sin red ni clave",
    "respaldo": "ModeloRespaldo, porque el modelo real no esta disponible",
    "real": "modelo real de Gemini",
    "ninguno": "ningun modelo disponible",
}


PARTE_MANUAL = """## Qué se observó

[COMPLETAR] Lo que viste al ejecutar y que las cifras no dicen.

## Qué no se probó

[COMPLETAR] Lo que esta ejecucion no demuestra, en una o dos frases.

## Siguiente paso

[COMPLETAR] Una sola accion concreta para la proxima iteracion.
"""


def comando(*args):
    r = subprocess.run(  # noqa: PLW1510
        args,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env={**os.environ, "SERVICIO_SIMULADO": "1"},
    )
    return r.returncode, r.stdout.strip()


def commit_del_codigo():
    codigo, hash_corto = comando(
        "git", "rev-parse", "--short", "HEAD"
    )
    if codigo != 0:
        return "sin repositorio git"
    _, cambios = comando(
        "git", "status", "--porcelain", "--", ".",
        f":!{REGISTRO.as_posix()}",
    )
    estado = (
        "con cambios sin confirmar" if cambios else "sin cambios"
    )
    return f"{hash_corto} ({estado})"


def imagenes():
    _, texto = comando(
        "docker", "compose", "ps", "--format", "json"
    )
    filas = [json.loads(ln) for ln in texto.splitlines() if ln]
    return ", ".join(
        f"{f['Image']} ({f['Health'] or f['State']})" for f in filas
    )


def pruebas():
    _, texto = comando(
        sys.executable, "-m", "pytest",
        "src", "tests/test_api.py", "tests/parciales", "-q",
    )
    pasan = re.search(r"(\d+) passed", texto)
    fallan = re.search(r"(\d+) failed", texto)
    return (
        int(pasan.group(1)) if pasan else 0,
        int(fallan.group(1)) if fallan else 0,
    )


def iteraciones():
    if not BITACORA.exists():
        return 0, 0
    filas = [
        ln
        for ln in BITACORA.read_text(encoding="utf-8").splitlines()
        if ln.startswith("| ") and ln[2].isdigit()
    ]
    conservadas = sum(1 for ln in filas if "| conservar |" in ln)
    return len(filas), conservadas


def modelo_activo():
    try:
        datos = httpx2.get(
            ee.DESTINOS["api"] + "/salud", timeout=5
        ).json()
    except (httpx2.HTTPError, ValueError):
        return "desconocido"
    return datos.get("modelo_activo", "desconocido")


def recuperacion_activa(modelo):
    if modelo == "real":
        return ("Recuperacion", "real", "indice de Chroma")
    return ("Recuperacion", "simulado", "corpus en memoria (servicio/cadena.py)")


def zona_automatica():
    resultados = ee.correr("interfaz")
    cumplidos = sum(1 for r in resultados if not r["motivos"])
    pasan, fallan = pruebas()
    hechas, conservadas = iteraciones()
    ahora = datetime.datetime.now(datetime.timezone.utc)  # noqa: UP017
    lineas = [
        "## Ejecucion",
        "",
        "| Campo | Valor |",
        "|---|---|",
        f"| Fecha (UTC) | {ahora:%Y-%m-%d %H:%M:%S} |",
        f"| Commit del código | {commit_del_codigo()} |",
        f"| Python | {platform.python_version()} |",
        f"| Imagenes | {imagenes()} |",
        "",
        "## Componentes",
        "",
        "| Componente | Modo | Detalle |",
        "|---|---|---|",
    ]
    modelo = modelo_activo()
    detalle = DETALLE_MODELO.get(modelo, "no se pudo consultar")
    filas = COMPONENTES + [
        recuperacion_activa(modelo),
        ("Modelo", modelo, detalle),
    ]
    lineas += [f"| {c} | {m} | {d} |" for c, m, d in filas]
    lineas += [
        "",
        "## Resultados",
        "",
        f"- Escenarios: {cumplidos} de {len(resultados)} cumplidos "  # noqa: ISC004
        "(por la interfaz).",
        f"- Pruebas automáticas: {pasan} pasan, {fallan} fallan.",
        f"- Ajustes: {hechas} iteraciones, {conservadas} conservadas "  # noqa: ISC004
        "(ver docs/bitacora_ajustes.md).",
        "",
        "| Escenario | Categoria | Resultado |",
        "|---|---|---|",
    ]
    for r in resultados:
        veredicto = (
            "pasa" if not r["motivos"] else "; ".join(r["motivos"])
        )
        lineas.append(
            f"| {r['id']} | {r['categoria']} | {veredicto} |"
        )
    return "\n".join(lineas)


def con_forma_de_secreto(texto):
    return bool(
        CLAVE_GOOGLE.search(texto) or ASIGNACION.search(texto)
    )


def armar(zona, previo):
    if previo and INICIO in previo and FIN in previo:
        antes, _, resto = previo.partition(INICIO)
        _, _, despues = resto.partition(FIN)
        return f"{antes}{INICIO}\n{zona}\n{FIN}{despues}"
    return (
        "# Registro de ejecucion\n\n"
        f"{INICIO}\n{zona}\n{FIN}\n\n{PARTE_MANUAL}"
    )


def main():
    try:
        httpx2.get(ee.DESTINOS["interfaz"] + "/salud", timeout=5)
    except httpx2.HTTPError:
        print(
            "La solucion no responde: ejecuta docker compose up -d"
        )
        return 1
    zona = zona_automatica()
    previo = (
        REGISTRO.read_text(encoding="utf-8")
        if REGISTRO.exists()
        else ""
    )
    texto = armar(zona, previo)
    if con_forma_de_secreto(texto):
        print("El registro tiene forma de secreto: no se escribio.")
        return 1
    REGISTRO.write_text(texto, encoding="utf-8")
    print(f"Registro escrito en {REGISTRO}")
    return 0


if __name__ == "__main__":
    sys.exit(main())