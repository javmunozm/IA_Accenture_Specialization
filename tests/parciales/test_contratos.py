import pytest

from src import api_cadena
from src.api_contratos import ContratoIncumplido, Fragmento, exigir

PREGUNTA = "Se puede pagar el video sin un borrador aprobado?"


class ModeloQueDevuelveUnObjeto:
    def generar(self, prompt):
        return {"respuesta": "Hace falta un borrador."}


def test_un_fragmento_correcto_cumple_el_contrato():
    fragmentos = [{"fuente": "guia_voz", "texto": "Hola."}]
    exigir(list[Fragmento], fragmentos, "recuperar")


def test_un_campo_con_otro_nombre_nombra_al_componente():
    fragmentos = [{"fuente": "guia_voz", "contenido": "Hola."}]
    with pytest.raises(ContratoIncumplido) as error:
        exigir(list[Fragmento], fragmentos, "recuperar")
    mensaje = str(error.value)
    assert mensaje.startswith("recuperar no cumple su contrato")
    assert "0.texto: Field required" in mensaje
    assert "0.contenido: Extra inputs are not permitted" in mensaje


def test_el_mensaje_no_incluye_el_contenido_recibido():
    fragmentos = [{"fuente": "guia_voz", "contenido": "SECRETO"}]
    with pytest.raises(ContratoIncumplido) as error:
        exigir(list[Fragmento], fragmentos, "recuperar")
    assert "SECRETO" not in str(error.value)


def test_la_cadena_rechaza_un_recuperador_con_otro_contrato(
    monkeypatch,
):
    monkeypatch.setattr(
        api_cadena, "recuperar", lambda pregunta: [{"contenido": "x"}]
    )
    with pytest.raises(ContratoIncumplido) as error:
        api_cadena.ejecutar(PREGUNTA)
    assert "recuperar" in str(error.value)


def test_la_cadena_rechaza_un_modelo_que_devuelve_un_objeto():
    modelo = ModeloQueDevuelveUnObjeto()
    with pytest.raises(ContratoIncumplido) as error:
        api_cadena.ejecutar(PREGUNTA, modelo=modelo)
    assert "generar" in str(error.value)