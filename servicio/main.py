from typing import Annotated

from fastapi import FastAPI, HTTPException, Path
from fastapi.responses import JSONResponse

from servicio import config, logica, respaldo
from servicio.errores import registrar
from servicio.esquemas import Consulta, Cotizacion, ErrorRespuesta, Respuesta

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
    503: {
        "model": ErrorRespuesta,
        "description": "El modelo no esta disponible.",
    },
}

SALUD_503 = {
    503: {
        "description": "No hay modelo que pueda responder: el cuerpo "
        "trae estado error y motivo."
    }
}

@app.get(
        "/salud", 
        tags=["sistema"], 
        summary="Comprobar el servicio",
        responses=SALUD_503)
def salud():
    modelo = (
        "configurado" if config.modelo_configurado() else "sin clave"
    )
    datos = {"entorno": config.entorno(), "modelo": modelo}
    try:
        activo = respaldo.elegir_modelo().nombre
    except respaldo.ModeloNoDisponible as error:
        datos |= {
            "estado": "error",
            "modelo_activo": "ninguno",
            "motivo": str(error),
        }
        return JSONResponse(datos, status_code=503)
    return {"estado": "ok", "modelo_activo": activo, **datos}


@app.post(
    "/consultas",
    response_model=Respuesta,
    tags=["consultas"],
    summary="Consultar los documentos",
    responses={422: ERRORES[422], 503: ERRORES[503]},
)
def consultar(consulta: Consulta):
    texto, fuentes = logica.responder(consulta.pregunta)
    return Respuesta(respuesta=texto, fuentes=fuentes)


@app.get(
    "/guiones/{guion_id}/cotizacion",
    response_model=Cotizacion,
    tags=["cotizaciones"],
    summary="Cotizar un guion",
    responses={404: ERRORES[404], 422: ERRORES[422]},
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
    cotizacion = logica.cotizar(guion_id)
    if cotizacion is None:
        raise HTTPException(404, f"No existe el guion {guion_id}.")
    return Cotizacion(guion_id=guion_id, **cotizacion)