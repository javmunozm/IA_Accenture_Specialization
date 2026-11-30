from typing import Annotated

from fastapi import FastAPI, HTTPException, Path

from src import api_logica
from src.api_errores import registrar
from src.api_esquemas import Consulta, Cotizacion, ErrorRespuesta, Respuesta

app = FastAPI(
    title="Servicio de produccion de avisos",
    version="0.2.0",
    description="Responde sobre las reglas de produccion, con sus "
    "fuentes, y cotiza guiones simulados.",
)
registrar(app)

ERRORES= {
    404: {
        "model": ErrorRespuesta,
        "description": "El recurso no existe.",
    },
    422: {"model": ErrorRespuesta, "description": "Entrada invalida."},
}

@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    return {"estado": "ok"}


@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar los documentos",
    responses={422:ERRORES[422]},
)
def consultar(consulta: Consulta):
    """Devuelve la respuesta y los documentos que la respaldan."""
    texto, fuentes = api_logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)


@app.get(
    "/guiones/{guion_id}/cotizacion",
    response_model=Cotizacion,
    tags=["cotizaciones"],
    summary="Cotizar un guion",
    responses=ERRORES,
)
def cotizar_guion(guion_id: Annotated[
        str,
        Path(
            pattern=r"^GUI-\d{4}$",
            description="Identificador con formato GUI-0000.",
            examples=["GUI-1001"],
        ),
    ],
    ):
    """Devuelve el costo del aviso con su desglose (precios simulados)."""
    cotizacion = api_logica.cotizar(guion_id)
    if cotizacion is None:
        raise HTTPException(404, f"No existe el guion {guion_id}.")
    return Cotizacion(guion_id=guion_id, **cotizacion)