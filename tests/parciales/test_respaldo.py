import os

import pytest
from fastapi.testclient import TestClient

from src import api_respaldo
from src.api_cadena import SIN_INFORMACION, ModeloSimulado
from src.api_main import app
from src.api_respaldo import (
    ModeloNoDisponible,
    ModeloReal,
    ModeloRespaldo,
    elegir_modelo,
)

PROMPT = (
    "Responde usando todo el contexto y cita su numero, como [1].\n"
    "Contexto:\n[1] La voz de borrador es gratuita.\n"
    "Pregunta: Cuanto cuesta la voz de borrador?"
)
VACIO = "Responde con el contexto.\nContexto:\n\nPregunta: Hola?"

cliente = TestClient(app, raise_server_exceptions=False)


@pytest.fixture(autouse=True)
def entorno_limpio(monkeypatch):
    """Nadie hereda las variables de la terminal ni las del .env."""
    monkeypatch.delenv("SERVICIO_SIMULADO", raising=False)
    monkeypatch.delenv("PERMITIR_RESPALDO", raising=False)
    if os.environ.get("PROBAR_REAL") != "1":
        monkeypatch.delenv("GEMINI_API_KEY", raising=False)


def pedir_el_real(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setenv("SERVICIO_SIMULADO", "0")


# --- Eleccion del modelo ---


def test_por_omision_atiende_el_modelo_simulado():
    assert elegir_modelo().nombre == "simulado"


def test_modelo_real_sin_clave_y_sin_permiso_falla_a_la_vista(
    monkeypatch,
):
    pedir_el_real(monkeypatch)
    with pytest.raises(ModeloNoDisponible) as error:
        elegir_modelo()
    assert "GEMINI_API_KEY" in str(error.value)


def test_el_respaldo_solo_entra_si_alguien_lo_permite(monkeypatch):
    pedir_el_real(monkeypatch)
    monkeypatch.setenv("PERMITIR_RESPALDO", "1")
    assert elegir_modelo().nombre == "respaldo"


def test_permitir_el_respaldo_no_afecta_si_no_se_pide_el_real(
    monkeypatch,
):
    monkeypatch.setenv("PERMITIR_RESPALDO", "1")
    assert elegir_modelo().nombre == "simulado"


def test_con_clave_pero_sin_cliente_integrado_sigue_sin_estar_listo(
    monkeypatch,
):
    pedir_el_real(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "clave-de-prueba")
    monkeypatch.setattr(api_respaldo, "CLIENTE_INTEGRADO", False)
    with pytest.raises(ModeloNoDisponible) as error:
        elegir_modelo()
    assert "cliente" in str(error.value)
    assert "clave-de-prueba" not in str(error.value)


def test_con_cliente_integrado_y_clave_atiende_el_real(monkeypatch):
    pedir_el_real(monkeypatch)
    monkeypatch.setenv("GEMINI_API_KEY", "clave-de-prueba")
    monkeypatch.setattr(api_respaldo, "CLIENTE_INTEGRADO", True)
    assert elegir_modelo().nombre == "real"


# --- las tres implementaciones ---


def implementaciones():
    return [
        pytest.param(ModeloSimulado, id="simulado"),
        pytest.param(ModeloRespaldo, id="respaldo"),
        pytest.param(ModeloReal, id="real"),
    ]


@pytest.fixture
def modelo(request):
    clase = request.param
    if clase is ModeloReal:
        motivo = ModeloReal.motivo_no_disponible()
        if motivo:
            pytest.skip(f"modelo real no disponible: {motivo}")
    return clase()


@pytest.mark.parametrize("modelo", implementaciones(), indirect=True)
def test_contrato_devuelve_un_texto(modelo):
    assert isinstance(modelo.generar(PROMPT), str)


@pytest.mark.parametrize("modelo", implementaciones(), indirect=True)
def test_contrato_sin_contexto_dice_que_no_sabe(modelo):
    assert modelo.generar(VACIO) == SIN_INFORMACION


@pytest.mark.parametrize("modelo", implementaciones(), indirect=True)
def test_contrato_tiene_un_nombre_que_se_puede_mostrar(modelo):
    assert modelo.nombre in {"simulado", "respaldo", "real"}


# --- La salud y el error 503 ---


def test_salud_dice_que_modelo_atiende():
    r = cliente.get("/salud")
    assert r.status_code == 200
    assert r.json()["modelo_activo"] == "simulado"


def test_salud_marca_el_respaldo_cuando_atiende(monkeypatch):
    pedir_el_real(monkeypatch)
    monkeypatch.setenv("PERMITIR_RESPALDO", "1")
    assert cliente.get("/salud").json()["modelo_activo"] == "respaldo"


def test_salud_falla_con_503_si_no_hay_modelo_ni_permiso(monkeypatch):
    pedir_el_real(monkeypatch)
    r = cliente.get("/salud")
    assert r.status_code == 503
    assert r.json()["modelo_activo"] == "ninguno"
    assert r.json()["motivo"] == "falta GEMINI_API_KEY"


def test_consultar_sin_modelo_ni_permiso_responde_503_claro(
    monkeypatch,
):
    pedir_el_real(monkeypatch)
    r = cliente.post("/consultas", json={"pregunta": "Hola que tal?"})
    assert r.status_code == 503
    assert r.json()["codigo"] == "modelo_no_disponible"