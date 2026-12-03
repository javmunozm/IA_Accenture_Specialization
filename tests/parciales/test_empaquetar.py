from servicio.cadena import SIN_INFORMACION, empaquetar

FRAGMENTOS = [
    {"fuente": "guia_voz", "texto": "La voz es gratuita."},
    {"fuente": "guia_voz", "texto": "El registro es cercano."},
    {"fuente": "formatos_entrega", "texto": "Vertical 9:16."},
]


def test_devuelve_el_texto_y_las_fuentes_citadas():
    assert empaquetar("Vertical 9:16. [3]", FRAGMENTOS) == (
        "Vertical 9:16. [3]",
        ["formatos_entrega"],
    )


def test_no_repite_fuentes():
    _, fuentes = empaquetar("Gratuita [1] y cercana [2]", FRAGMENTOS)
    assert fuentes == ["guia_voz"]


def test_sin_citas_validas_no_hay_respuesta():
    for texto in ("Sin ninguna cita.", "Cita inventada [9]"):
        assert empaquetar(texto, FRAGMENTOS) == (SIN_INFORMACION, [])


def test_contrato_las_fuentes_son_una_lista_de_textos():
    for texto in ("Uno [1]", "Dos [1] [3]", "Ninguno"):
        _, fuentes = empaquetar(texto, FRAGMENTOS)
        assert isinstance(fuentes, list)
        assert all(isinstance(f, str) for f in fuentes)