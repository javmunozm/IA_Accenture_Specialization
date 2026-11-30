import uvicorn

from servicio import logica
from servicio.main import app


def falla(pregunta):
    raise RuntimeError("clave secreta abc123")


logica.responder = falla
uvicorn.run(app, port=8071)