from servicio.logica import cotizar


def test_guion_con_una_escena_larga():
    assert cotizar("GUI-1001")["total_usd"] == 3.65


def test_guion_con_dos_escenas_largas():
    assert cotizar("GUI-1002")["total_usd"] == 2.93


def test_guion_inexistente_devuelve_none():
    assert cotizar("GUI-9999") is None


def test_no_corrige_identificadores_mal_escritos():
    assert cotizar("gui-1001") is None


def test_contrato_la_cotizacion_es_none_o_trae_sus_campos():
    campos = {
        "escenas": int,
        "video_borrador_usd": float,
        "video_final_usd": float,
        "voz_usd": float,
        "total_usd": float,
    }
    for guion in ("GUI-1001", "GUI-1002", "GUI-9999"):
        cotizacion = cotizar(guion)
        if cotizacion is None:
            continue
        assert set(cotizacion) == set(campos)
        for campo, tipo in campos.items():
            assert isinstance(cotizacion[campo], tipo)