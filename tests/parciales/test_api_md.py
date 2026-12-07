import generar_api_md as g
from servicio.main import app


def test_curl_de_un_get():
    ej = {"metodo": "GET", "ruta": "/salud"}
    assert g.curl(ej) == "curl -s http://127.0.0.1:8000/salud"


def test_curl_de_un_post_lleva_cabecera_y_cuerpo():
    ej = {"metodo": "POST", "ruta": "/consultas", "json": {"a": "\u00e9"}}
    orden = g.curl(ej)
    assert "-X POST" in orden
    assert "Content-Type: application/json" in orden
    assert "\"a\": \"\u00e9\"" in orden


def test_regla_resume_longitud_y_formato():
    assert g.regla({"minLength": 3, "maxLength": 500}) == "3 a 500 caracteres"
    assert g.regla({"pattern": "^GUI-\\d{4}$"}) == "formato `^GUI-\\d{4}$`"
    assert g.regla({}) == "sin restriccion"


def test_los_envios_se_documentan_bajo_su_plantilla():
    ruta = g.ruta_de("/guiones/GUI-1001/cotizacion")
    assert ruta == "/guiones/{guion_id}/cotizacion"


def test_comprobar_detecta_un_documento_viejo(tmp_path, monkeypatch):
    viejo = tmp_path / "api.md"
    viejo.write_text("# viejo", encoding="utf-8")
    monkeypatch.setattr(g, "SALIDA", viejo)
    assert g.main(["--comprobar"]) == 1


def test_comprobar_acepta_el_documento_nuevo(tmp_path, monkeypatch):
    nuevo = tmp_path / "api.md"
    monkeypatch.setattr(g, "SALIDA", nuevo)
    assert g.main([]) == 0
    assert g.main(["--comprobar"]) == 0


def test_todas_las_operaciones_tienen_ejemplos():
    assert g.sin_ejemplos(app.openapi()) == []


def test_una_operacion_sin_ejemplos_se_nombra(monkeypatch):
    monkeypatch.setattr(g, "EJEMPLOS", g.EJEMPLOS[:1])
    assert "POST /consultas" in g.sin_ejemplos(app.openapi())