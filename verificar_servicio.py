from fastapi.testclient import TestClient

from servicio.main import app

cliente = TestClient(app)
PREGUNTA = "Se puede pagar el video sin un borrador aprobado?"
SIN_COBERTURA = "Cuanto cobra la agencia por un aviso de radio?"


def esquema():
    return cliente.get("/openapi.json").json()


def docs_navegables():
    r = cliente.get("/docs")
    if r.status_code != 200:
        return False, f"/docs responde {r.status_code}"
    return True, f"rutas documentadas: {sorted(esquema()['paths'])}"

def campos_documentados():
    esquemas = esquema()["components"]["schemas"]
    sin = [
        f"{nombre}.{campo}"
        for nombre in ("Consulta", "Respuesta", "Cotizacion")
        for campo, datos in esquemas[nombre]["properties"].items()
        if "description" not in datos
    ]
    if sin:
        return False, f"sin descripcion: {sin}"
    return True, "todos los campos tienen descripcion"

def ca_01():
    r = cliente.post("/consultas", json={"pregunta": PREGUNTA})
    ok = r.status_code == 200 and set(r.json()) == {
        "respuesta",
        "fuentes",
    }
    return ok, f"estado {r.status_code}, campos {sorted(r.json())}"


def ca_02():
    r = cliente.post("/consultas", json={"pregunta": PREGUNTA})
    datos = r.json()
    ok = (
        "reglas_produccion" in datos["fuentes"]
        and "borrador" in datos["respuesta"]
    )
    return ok, f"fuentes: {datos['fuentes']}"


def ca_03():
    total = cliente.get("/guiones/GUI-1001/cotizacion").json()["total_usd"]
    return total == 3.65, f"total_usd: {total}"


def ca_04():
    r = cliente.post("/consultas", json={"pregunta": SIN_COBERTURA})
    datos = r.json()
    ok = datos["fuentes"] == [] and "informacion" in datos["respuesta"]
    return ok, f"fuentes: {datos['fuentes']}"


def ca_10():
    totales = [
        cliente.get(f"/guiones/{guion}/cotizacion").json()["total_usd"]
        for guion in ("GUI-1001", "GUI-1002")
    ]
    return totales == [3.65, 2.93], f"totales: {totales}"


COMPROBACIONES = [
    ("DOC-1", "documentacion en /docs", docs_navegables),
    ("DOC-2", "campos documentados", campos_documentados),
    ("CA-01", "respuesta con respuesta y fuentes", ca_01),
    ("CA-02", "fuente reglas_produccion", ca_02),
    ("CA-03", "cotizacion de GUI-1001", ca_03),
    ("CA-04", "sin informacion: no inventa", ca_04),
    ("CA-10", "totales iguales al calculo a mano", ca_10),
]


def ejecutar(comprobaciones):
    cumplidas = 0
    for id_, descripcion, prueba in comprobaciones:
        try:
            ok, evidencia = prueba()
        except Exception as error:  # noqa: BLE001
            ok = False
            evidencia = f"error: {type(error).__name__}({error})"
        estado = "PASA " if ok else "FALLA"
        print(f"{estado} {id_} {descripcion} -> {evidencia}")
        cumplidas += 1 if ok else 0
    print(
        f"\n{cumplidas} de {len(comprobaciones)} comprobaciones cumplidas"
    )
    return cumplidas == len(comprobaciones)


if __name__ == "__main__":
    raise SystemExit(0 if ejecutar(COMPROBACIONES) else 1)