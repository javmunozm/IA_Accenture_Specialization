from servicio.cadena import construir_prompt

UNO = [{"fuente": "guia_voz", "texto": "La voz de borrador es gratuita."}]
DOS = UNO + [{"fuente": "formatos_entrega", "texto": "Vertical 9:16."}]


def test_el_prompt_incluye_la_pregunta_y_el_contexto():
    prompt = construir_prompt("Cuanto cuesta la voz?", UNO)
    assert "Pregunta: Cuanto cuesta la voz?" in prompt
    assert "[1] La voz de borrador es gratuita." in prompt


def test_varios_fragmentos_van_uno_por_linea():
    lineas = construir_prompt("Que se entrega?", DOS).splitlines()
    assert "[1] La voz de borrador es gratuita." in lineas
    assert "[2] Vertical 9:16." in lineas


def test_sin_fragmentos_el_contexto_queda_vacio():
    assert "Contexto:\n\nPregunta:" in construir_prompt("Hola?", [])


def test_contrato_el_prompt_es_un_texto():
    for fragmentos in ([], UNO, DOS):
        assert isinstance(construir_prompt("Hola?", fragmentos), str)