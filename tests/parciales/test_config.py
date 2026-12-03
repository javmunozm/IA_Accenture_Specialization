import pytest

from src import api_config


def test_entorno_por_omision_es_desarrollo(monkeypatch):
    monkeypatch.delenv("ENTORNO", raising=False)
    assert api_config.entorno() == "desarrollo"


def test_entorno_toma_el_valor_de_la_variable(monkeypatch):
    monkeypatch.setenv("ENTORNO", "produccion")
    assert api_config.entorno() == "produccion"


def test_sin_clave_el_modelo_no_esta_configurado(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    assert api_config.modelo_configurado() is False


def test_con_clave_el_modelo_esta_configurado(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "clave-de-prueba")
    assert api_config.modelo_configurado() is True


def test_clave_vacia_cuenta_como_ausente(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "")
    assert api_config.modelo_configurado() is False


def test_sin_clave_pedirla_falla_nombrando_la_variable(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(api_config.ConfiguracionIncompleta) as error:
        api_config.clave_modelo()
    assert "GEMINI_API_KEY" in str(error.value)


def test_contrato_la_clave_es_un_texto_y_no_se_filtra_al_error(
    monkeypatch,
):
    monkeypatch.setenv("GEMINI_API_KEY", "clave-de-prueba")
    assert isinstance(api_config.clave_modelo(), str)
    monkeypatch.delenv("GEMINI_API_KEY")
    with pytest.raises(api_config.ConfiguracionIncompleta) as error:
        api_config.clave_modelo()
    assert "clave-de-prueba" not in str(error.value)