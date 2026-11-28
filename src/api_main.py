from fastapi import FastAPI

from src import api_logica
from src.api_esquemas import Consulta, Cotizacion, Respuesta

app = FastAPI(
    title="Servicio de produccion de avisos",
    version="0.1.0",
    description="Responde sobre las reglas de produccion, con sus "
    "fuentes, y cotiza guiones simulados.",
)


@app.get("/salud", tags=["sistema"], summary="Comprobar el servicio")
def salud():
    return {"estado": "ok"}


@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar los documentos",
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
)
def cotizar_guion(guion_id: str):
    """Devuelve el costo del aviso con su desglose (precios simulados)."""
    return Cotizacion(guion_id=guion_id, **api_logica.cotizar(guion_id))