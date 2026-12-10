import re

import medir_guion as m

TEXTO = m.GUION.read_text(encoding="utf-8")
DICE = int(re.search(r"(\d+)\s+pruebas", TEXTO).group(1))


def test_el_guion_del_proyecto_cumple_las_reglas_baratas():
    for regla in (
        m.secciones_y_tiempo, m.palabras_por_seccion,
        m.identificadores, m.riesgos_mayores, m.diapositivas,
        m.pendientes_y_secretos,
    ):
        ok, evidencia = regla(TEXTO)
        assert ok, evidencia


def test_una_seccion_que_no_cabe_en_su_tiempo_falla():
    largo = TEXTO.replace(
        "## 2. Arquitectura",
        "Otra frase de relleno. " * 12 + "\n\n## 2. Arquitectura",
    )
    ok, evidencia = m.palabras_por_seccion(largo)
    assert not ok
    assert "problema" in evidencia


def test_un_tiempo_que_no_suma_ocho_falla():
    ok, evidencia = m.secciones_y_tiempo(
        TEXTO.replace("## 2. Arquitectura (2 min)",
                      "## 2. Arquitectura (3 min)")
    )
    assert not ok
    assert "9" in evidencia


def test_un_identificador_que_no_existe_falla():
    ok, evidencia = m.identificadores(TEXTO.replace("(D-06)", "(D-07)"))
    assert not ok
    assert "D-07 no existe" in evidencia


def test_ped_1001_no_se_confunde_con_un_identificador():
    citados = m.citados("Referencia PED-1001, GUI-1001 y D-03.")
    assert citados == {"D-03"}


def test_sin_los_riesgos_mayores_falla():
    riesgos = m.cuerpo_de(TEXTO, "riesgos")
    otro = TEXTO.replace(riesgos, riesgos.replace("R-06", "R-02"))
    ok, evidencia = m.riesgos_mayores(otro)
    assert not ok
    assert "R-06" in evidencia


def test_una_tecnologia_que_no_existe_falla():
    ok, evidencia = m.tecnologias(TEXTO + "\nLas colas viven en Redis.\n")
    assert not ok
    assert "Redis" in evidencia


def test_demasiadas_diapositivas_fallan():
    filas = "".join(f"| {n} | Demo | Paso {n} |\n" for n in (7, 8, 9))
    ok, evidencia = m.diapositivas(TEXTO.rstrip("\n") + "\n" + filas)
    assert not ok
    assert "9 diapositivas" in evidencia


def test_una_marca_de_pendiente_falla():
    ok, evidencia = m.pendientes_y_secretos(TEXTO + "\n[COMPLETAR]\n")
    assert not ok
    assert "pendiente" in evidencia


def test_una_cifra_vieja_falla(monkeypatch):
    monkeypatch.setattr(m, "pruebas_que_pasan", lambda: DICE + 1)
    ok, evidencia = m.cifras(TEXTO)
    assert not ok
    assert f"dice {DICE} pruebas y hay {DICE + 1}" in evidencia


def test_las_cifras_vigentes_pasan(monkeypatch):
    monkeypatch.setattr(m, "pruebas_que_pasan", lambda: DICE)
    ok, evidencia = m.cifras(TEXTO)
    assert ok, evidencia


def test_un_guion_sin_cifras_no_pasa_en_vacio():
    ok, _ = m.cifras("Un guion sin numeros.")
    assert not ok


def test_un_paso_que_no_coincide_con_la_demo_falla():
    otro = TEXTO.replace("PASO-3 La cotizacion de un guion",
                         "PASO-3 El estado de un pedido")
    ok, evidencia = m.demo_coincide(otro)
    assert not ok
    assert "PASO-3" in evidencia


def test_un_paso_de_menos_falla():
    otro = TEXTO.replace("- PASO-7 Una falla honesta sin modelo\n", "")
    ok, evidencia = m.demo_coincide(otro)
    assert not ok
    assert "6 pasos y la demo tiene 7" in evidencia


def test_un_guion_sin_pasos_falla():
    otro = re.sub(r"^- PASO-(\d+) ", "- ", TEXTO, flags=re.M)  # noqa: FURB167
    ok, evidencia = m.demo_coincide(otro)
    assert not ok
    assert "no lista pasos" in evidencia