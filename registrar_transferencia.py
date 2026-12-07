import datetime
import hashlib
import json
import sys
from pathlib import Path

from transferencia import LECTOR, META, OBSERVACIONES, PASADAS

REGISTRO = Path("docs/prueba_transferencia.md")


def huella():
    datos = {
        "lector": LECTOR,
        "pasadas": PASADAS,
        "observaciones": OBSERVACIONES,
    }
    texto = json.dumps(datos, sort_keys=True, ensure_ascii=True)
    return hashlib.sha256(texto.encode()).hexdigest()[:12]


def cumple(p):
    return (
        p["llego_a_respuesta"]
        and p["minutos"] <= META["minutos"]
        and p["preguntas_al_autor"] <= META["preguntas"]
    )


def resumen():
    lineas = []
    for p in PASADAS:
        meta = "cumple la meta" if cumple(p) else "no cumple la meta"
        lineas.append(
            f"pasada {p['numero']}: {p['minutos']} min, "
            f"{p['preguntas_al_autor']} preguntas, {meta}"
        )
    resueltas = sum(o["estado"] == "resuelta" for o in OBSERVACIONES)
    declaradas = sum(o["estado"] == "declarada" for o in OBSERVACIONES)
    lineas.append(
        f"{len(OBSERVACIONES)} observaciones: {resueltas} resueltas, "
        f"{declaradas} declaradas"
    )
    return lineas


def escribir_registro():
    lineas = [
        "# Prueba de transferencia",
        "",
        f"Fecha: {datetime.date.today().isoformat()}",
        f"Lector: {LECTOR}",
        f"Meta: llegar a la primera respuesta en {META['minutos']} "  # noqa: ISC004
        "minutos o menos y sin preguntas.",
        f"Huella del registro: {huella()}",
        "",
        "## Pasadas",
        "",
        "| Pasada | Minutos | Preguntas al autor | Resultado |",
        "|---|---|---|---|",
    ]
    for p in PASADAS:
        resultado = "cumple" if cumple(p) else "no cumple"
        lineas.append(
            f"| {p['numero']} | {p['minutos']} | "
            f"{p['preguntas_al_autor']} | {resultado} |"
        )
    lineas += [
        "",
        "## Observaciones",
        "",
        "| ID | Pasada | Momento | Que paso | Causa | Arreglo | Estado |",
        "|---|---|---|---|---|---|---|",
    ]
    for o in OBSERVACIONES:
        lineas.append(
            f"| {o['id']} | {o['pasada']} | {o['momento']} | "
            f"{o['que_paso']} | {o['causa']} | {o['arreglo']} | "
            f"{o['estado']} |"
        )
    REGISTRO.write_text("\n".join(lineas) + "\n", encoding="utf-8")


def main(argumentos):
    for linea in resumen():
        print(linea)
    if "--escribir" in argumentos:
        escribir_registro()
        print(f"registro escrito en {REGISTRO}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))