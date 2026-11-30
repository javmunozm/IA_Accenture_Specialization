import uvicorn

from src import api_logica
from src.api_main import app


def falla(pregunta):
    raise RuntimeError("clave secreta abc123")


api_logica.responder = falla
uvicorn.run(app, port=8071)