import ensayo_demo as e

SALUD = e.PASOS[0]


def test_un_paso_con_la_respuesta_esperada_pasa():
    ok, evidencia = e.evaluar(
        SALUD, 200, '{"estado":"ok","modelo_activo":"simulado"}', 0.1
    )
    assert ok, evidencia


def test_un_estado_distinto_falla():
    ok, evidencia = e.evaluar(SALUD, 503, "{}", 0.1)
    assert not ok
    assert "estado 503 y se esperaba 200" in evidencia


def test_un_texto_ausente_falla():
    ok, evidencia = e.evaluar(SALUD, 200, '{"estado":"ok"}', 0.1)
    assert not ok
    assert "no contiene" in evidencia


def test_una_respuesta_lenta_falla():
    texto = '{"modelo_activo":"simulado"}'
    ok, evidencia = e.evaluar(SALUD, 200, texto, 2.5)
    assert not ok
    assert "tardo 2.5 s" in evidencia


def test_si_el_servicio_no_arranca_ningun_paso_pasa_en_vacio():
    resultados, _, _ = e.ensayar({"con_modelo": None,
                                  "sin_modelo": None})
    assert len(resultados) == len(e.PASOS)
    assert not any(ok for _, _, ok, _ in resultados)


def test_hablar_mas_de_la_cuenta_no_cabe():
    ok, _ = e.tiempo(habla=70, servicio=0.0)
    assert not ok
    ok, _ = e.tiempo(habla=40, servicio=0.0)
    assert ok


def test_los_pasos_van_en_orden_y_sin_repetir():
    ids = [p["id"] for p in e.PASOS]
    assert ids == [f"PASO-{n}" for n in range(1, len(e.PASOS) + 1)]


def test_cada_paso_usa_un_servidor_conocido():
    assert all(p["servidor"] in e.PUERTOS for p in e.PASOS)


def test_la_huella_cambia_si_cambia_una_respuesta():
    antes = [[200, "a"], [404, "b"]]
    despues = [[200, "a"], [404, "c"]]
    assert e.huella(antes) != e.huella(despues)


def test_el_respaldo_lista_cada_paso_con_su_huella():
    registros = [[p["estado"], "{}"] for p in e.PASOS]
    texto = e.documento(registros)
    assert f"Huella del respaldo: {e.huella(registros)}" in texto
    for p in e.PASOS:
        assert f"## {p['id']} {p['titulo']}" in texto