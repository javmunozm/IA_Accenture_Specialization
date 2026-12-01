import pytest
from fastapi.testclient import TestClient

from src.api_main import app
from src.casos_api import CASOS, ejecutar_caso

cliente = TestClient(app, raise_server_exceptions=False)

@pytest.mark.parametrize("caso", CASOS, ids=[c["id"] for c in CASOS])
def test_caso(caso):
    ok, estado, cuerpo = ejecutar_caso(cliente, caso)
    assert ok, (
        f"{caso['id']}: esperado {caso['estado']} con "
        f"{caso['contiene']!r}, obtenido {estado}: {cuerpo[:80]}"
    )