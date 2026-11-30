import logging 

from fastapi.testclient import TestClient

from src import api_logica
from src.api_main import app

logging.basicConfig(
    level=logging.ERROR, format="%(levelname)s:%(name)s:%(message)s"
)


def falla(pregunta):
    raise RuntimeError("clave secreta abc123")

api_logica.responder = falla
cliente = TestClient(app, raise_server_exceptions=False)
r = cliente.post("/consultas", json={"pregunta": "Hola, que tal?"})
print(r.status_code, r.text)