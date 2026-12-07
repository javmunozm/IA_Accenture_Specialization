import re
import sys
import textwrap
from pathlib import Path

from registrar_transferencia import REGISTRO, cumple, huella
from transferencia import (
    CAUSAS,
    ESTADOS,
    META,
    OBSERVACIONES,
    PASADAS,
)

CAMPOS = (
    "id", "pasada", "momento", "que_paso", "pregunto", "causa",
    "arreglo", "estado",
)
HUELLA = re.compile(r"Huella del registro: ([0-9a-f]{12})")


def estructura():
    malos = []
    for o in OBSERVACIONES:
        faltan = [c for c in CAMPOS if c not in o]
        if faltan:
            malos.append(f"{o.get('id', '?')}: falta {', '.join(faltan)}")
        elif o["causa"] not in CAUSAS or o["estado"] not in ESTADOS:
            malos.append(f"{o['id']}: causa o estado fuera de la lista")
    if malos:
        return False, "; ".join(malos)
    return True, f"{len(OBSERVACIONES)} observaciones completas"


def meta_cumplida():
    ultima = PASADAS[-1]
    if not cumple(ultima):
        return False, (
            f"la ultima pasada tardo {ultima['minutos']} min con "
            f"{ultima['preguntas_al_autor']} preguntas; la meta es "
            f"{META['minutos']} min y {META['preguntas']} preguntas"
        )
    return True, (
        f"la pasada {ultima['numero']} llego en {ultima['minutos']} min "
        "y sin preguntas"
    )


def preguntas_coherentes():
    malos = []
    for p in PASADAS:
        suma = sum(
            o["pregunto"] for o in OBSERVACIONES
            if o["pasada"] == p["numero"]
        )
        if suma != p["preguntas_al_autor"]:
            malos.append(
                f"pasada {p['numero']}: dice {p['preguntas_al_autor']} y "
                f"las observaciones suman {suma}"
            )
    if malos:
        return False, "; ".join(malos)
    return True, "las preguntas de cada pasada coinciden"


def arreglos_aplicados():
    malos, revisados = [], 0
    for o in OBSERVACIONES:
        if o["estado"] != "resuelta":
            continue
        archivo, frase = o["verificacion"]
        ruta = Path(archivo)
        texto = ruta.read_text(encoding="utf-8") if ruta.exists() else ""
        if frase not in texto:
            malos.append(f"{o['id']}: {archivo} no dice {frase!r}")
        revisados += 1
    if malos:
        return False, "; ".join(malos)
    return True, f"{revisados} arreglos aparecen donde se dijo"


def productos_declarados():
    malos = []
    for o in OBSERVACIONES:
        if o["causa"] != "producto":
            continue
        ref = o.get("ref", "")
        if o["estado"] != "declarada" or not re.fullmatch(r"LIM-\d{2}", ref):
            malos.append(f"{o['id']}: sin limitacion LIM-xx")
    if malos:
        return False, "; ".join(malos)
    return True, "lo que es del producto se declara como limitacion"


def registro_vigente():
    if not REGISTRO.exists():
        return False, f"no existe {REGISTRO}"
    encontrada = HUELLA.search(REGISTRO.read_text(encoding="utf-8"))
    if not encontrada:
        return False, f"{REGISTRO} no trae la huella"
    if encontrada.group(1) != huella():
        return False, (
            f"huella {encontrada.group(1)}, el registro es {huella()}: "
            "vuelve a escribirlo"
        )
    return True, f"registro {huella()}"


REGLAS = [
    ("TRA-1", "estructura", estructura),
    ("TRA-2", "meta", meta_cumplida),
    ("TRA-3", "preguntas", preguntas_coherentes),
    ("TRA-4", "arreglos", arreglos_aplicados),
    ("TRA-5", "producto", productos_declarados),
    ("TRA-6", "registro", registro_vigente),
]


def main():
    cumplidas = 0
    for id_, nombre, regla in REGLAS:
        ok, evidencia = regla()
        cumplidas += ok
        marca = "PASA " if ok else "FALLA"
        linea = f"{marca} {id_} {nombre} -> {evidencia}"
        print(textwrap.fill(linea, 70, subsequent_indent="      "))
    print(f"\n{cumplidas} de {len(REGLAS)} comprobaciones cumplidas")
    return 0 if cumplidas == len(REGLAS) else 1


if __name__ == "__main__":
    sys.exit(main())