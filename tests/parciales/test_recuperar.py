from servicio.cadena import recuperar


def test_borrador_trae_las_reglas_de_produccion():
    fragmentos = recuperar("Se puede pagar el video sin un borrador?")
    assert [f["fuente"] for f in fragmentos] == ["reglas_produccion"]
    assert "borrador gratuito aprobado" in fragmentos[0]["texto"]


def test_cotizar_trae_la_estrategia_de_costos():
    fragmentos = recuperar("Como se cotiza un aviso?")
    assert [f["fuente"] for f in fragmentos] == ["estrategia_costos"]
    assert "se cotiza completo" in fragmentos[0]["texto"]


def test_pregunta_fuera_de_los_documentos_no_trae_nada():
    assert recuperar("Cuanto cobra la agencia por un aviso de radio?") == []


def test_no_distingue_mayusculas():
    assert recuperar("FORMATO") == recuperar("formato")


def test_contrato_cada_fragmento_tiene_fuente_y_texto():
    for pregunta in ("borrador", "saldo", "formato y voz"):
        for fragmento in recuperar(pregunta):
            assert set(fragmento) == {"fuente", "texto"}
            assert all(isinstance(v, str) for v in fragmento.values())


def test_imagenes_con_tilde_trae_los_patrones_de_imagen():
    fragmentos = recuperar("Cuantas imágenes se generan por escena?")
    assert [f["fuente"] for f in fragmentos] == ["patrones_imagen"]


def test_presupuesto_trae_la_estrategia_de_costos():
    fragmentos = recuperar("Como se arma el presupuesto de un aviso?")
    assert [f["fuente"] for f in fragmentos] == ["estrategia_costos"]


def test_tilde_como_signo_suelto_se_trata_como_tilde():
    suelta = "Cuantas ima\u0301genes se generan por escena?"
    unida = "Cuantas im\u00e1genes se generan por escena?"
    assert recuperar(suelta) == recuperar(unida) != []



def test_limitacion_lim_02_otro_idioma_y_sinonimos():
    """Documenta lo que no hace: ver LIM-02 en docs/limitaciones.md."""
    assert recuperar("How does draft approval work?") == []
    assert recuperar("Cuanto cuesta un aviso?") == []