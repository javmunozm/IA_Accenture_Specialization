import copy

import registrar_transferencia as r
import verificar_transferencia as v

PASADA = {"numero": 1, "minutos": 20, "preguntas_al_autor": 0,
          "llego_a_respuesta": True}


def test_la_meta_exige_tiempo_y_cero_preguntas():
    assert r.cumple(PASADA)
    assert not r.cumple({**PASADA, "minutos": 31})
    assert not r.cumple({**PASADA, "preguntas_al_autor": 1})


def test_las_preguntas_de_cada_pasada_coinciden():
    ok, _ = v.preguntas_coherentes()
    assert ok


def test_una_pregunta_de_mas_se_detecta(monkeypatch):
    pasadas = copy.deepcopy(v.PASADAS)
    pasadas[0]["preguntas_al_autor"] += 1
    monkeypatch.setattr(v, "PASADAS", pasadas)
    ok, evidencia = v.preguntas_coherentes()
    assert not ok
    assert "pasada 1" in evidencia


def test_un_producto_sin_limitacion_no_pasa(monkeypatch):
    obs = copy.deepcopy(v.OBSERVACIONES)
    for o in obs:
        if o["causa"] == "producto":
            o.pop("ref", None)
    monkeypatch.setattr(v, "OBSERVACIONES", obs)
    ok, _ = v.productos_declarados()
    assert not ok


def test_la_huella_cambia_si_cambia_una_observacion(monkeypatch):
    antes = r.huella()
    obs = copy.deepcopy(r.OBSERVACIONES)
    obs[0]["momento"] += "."
    monkeypatch.setattr(r, "OBSERVACIONES", obs)
    assert r.huella() != antes