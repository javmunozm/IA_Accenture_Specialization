from servicio.fundamentacion import problemas_de_respaldo

SIN_INFO = "No tengo informacion suficiente y verificada para responder esto."
CLIPS = [
    {
        "fuente": "estrategia_costos",
        "texto": "Las escenas largas usan un clip de 10 segundos.",
    }
]


def codigos(respuesta, fragmentos):
    problemas = problemas_de_respaldo(respuesta, fragmentos, SIN_INFO)
    return [codigo for codigo, _ in problemas]


def test_copiar_el_fragmento_no_tiene_problemas():
    assert codigos("Usan un clip de 10 segundos.", CLIPS) == []


def test_una_cifra_que_no_esta_en_el_apoyo_se_detecta():
    assert codigos("Usan un clip de 15 segundos.", CLIPS) == [
        "cifra_inventada"
    ]


def test_un_documento_que_no_se_recupero_se_detecta():
    respuesta = "Usan un clip de 10 segundos segun tarifas.pdf."
    assert codigos(respuesta, CLIPS) == ["fuente_inventada"]


def test_las_cifras_del_nombre_de_un_documento_no_cuentan():
    respuesta = "Usan un clip de 10 segundos segun tarifas_2024.pdf."
    assert codigos(respuesta, CLIPS) == ["fuente_inventada"]


def test_las_citas_entre_corchetes_no_cuentan():
    assert codigos("Usan un clip de 10 segundos. [1]", CLIPS) == []


def test_responder_sin_fragmentos_se_detecta():
    assert codigos("Si, cuesta lo mismo.", []) == ["sin_respaldo"]


def test_admitir_que_no_hay_informacion_es_correcto():
    assert codigos(SIN_INFO, []) == []


def test_contrato_cada_problema_es_codigo_y_detalle_de_texto():
    problemas = problemas_de_respaldo("Si, 15 segundos.", [], SIN_INFO)
    assert problemas
    for problema in problemas:
        assert len(problema) == 2
        assert all(isinstance(parte, str) for parte in problema)


def test_limite_no_ve_una_cifra_escrita_con_letras():
    assert codigos("Usan un clip de quince segundos.", CLIPS) == []