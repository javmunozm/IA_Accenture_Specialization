from servicio.cadena import SIN_INFORMACION, ModeloSimulado

PROMPT = (
    "Responde solo con el contexto.\n"
    "Contexto:\n[1] La voz es gratuita.\n[2] Vertical 9:16.\n"
    "Pregunta: Que se entrega?"
)
VACIO = "Responde solo con el contexto.\nContexto:\n\nPregunta: Hola?"


def test_responde_con_lo_que_dice_el_contexto():
    assert ModeloSimulado().generar(PROMPT) == "La voz es gratuita. [1]"


def test_sin_contexto_dice_que_no_sabe():
    assert ModeloSimulado().generar(VACIO) == SIN_INFORMACION


def test_contrato_devuelve_un_texto():
    for prompt in (PROMPT, VACIO):
        assert isinstance(ModeloSimulado().generar(prompt), str)


def test_con_la_instruccion_de_todo_el_contexto_junta_las_lineas():
    prompt = PROMPT.replace("solo con el", "usando todo el")
    assert ModeloSimulado().generar(prompt) == (
        "La voz es gratuita. [1] Vertical 9:16. [2]"
    )