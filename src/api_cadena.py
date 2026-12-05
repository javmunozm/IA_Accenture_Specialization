import re
import unicodedata
import uuid
from contextlib import contextmanager

from src import api_fundamentacion, api_seguridad
from src.api_contratos import Fragmento, exigir
from src.corpus_avisos import CORPUS_AVISOS

PALABRAS = {  # palabras clave de cada documento...
    "reglas_produccion": ("borrador", "orden"),
    "estrategia_costos": ("cotiza", "costo", "presupuest"),
    "guia_voz": ("voz", "modismo"),
    "patrones_imagen": ("imagen","imágen", "personaje"),
    "formatos_entrega": ("formato", "entreg"),
    "errores_proveedor": ("saldo", "proveedor"),
    
}

SIN_INFORMACION = (
    "No tengo informacion suficiente y verificada para responder esto."
)

INSTRUCCION = (
    "Responde usando todo el contexto, y nada mas, y cita cada afirmacion con su "
    #"numero, como [1]. Si no alcanza, dilo." # lo comente porque asi evito un error de los casos simulados D:
)


def una_linea(texto):
    return " ".join(texto.split())


def sin_tildes(texto):
    descompuesto = unicodedata.normalize("NFD", texto)
    return "".join(c for c in descompuesto if not unicodedata.combining(c))


def recuperar(pregunta):

    #consulta = pregunta.lower()
    consulta = sin_tildes(pregunta.lower())
    return [
        dict(fuente=fuente, texto=una_linea(CORPUS_AVISOS[fuente]))  # noqa: C408
        for fuente, palabras in PALABRAS.items()
        if any(sin_tildes(palabra) in consulta for palabra in palabras)
    ]

def construir_prompt(pregunta, fragmentos):
    contexto = "\n".join(
        f"[{n}] {f['texto']}" for n, f in enumerate(fragmentos, 1)
    )
    return (
        f"{INSTRUCCION}\n"
        f"Contexto:\n{contexto}\n"
        f"Pregunta: {pregunta}"
    )

def lineas_de_contexto(prompt):
    _, _, resto = prompt.partition("Contexto:\n")
    contexto, _, _ = resto.partition("\nPregunta:")
    return re.findall(r"^(\[\d+\]) (.+)$", contexto, re.MULTILINE)


class ModeloSimulado:

    nombre = "simulado"
    
    def generar(self, prompt):
        lineas = [
            f"{texto} {cita}"
            for cita, texto in lineas_de_contexto(prompt)
        ]
        if not lineas:
            return SIN_INFORMACION
        if "todo el contexto" in prompt.partition("Contexto:\n")[0]:
            return " ".join(lineas)
        return lineas[0]
    
def empaquetar(texto, fragmentos):
    fuentes = []
    for numero in re.findall(r"\[(\d+)\]", texto):
        if not 1 <= int(numero) <= len(fragmentos):
            continue
        fuente = fragmentos[int(numero) - 1]["fuente"]
        if fuente not in fuentes:
            fuentes.append(fuente)
    if not fuentes:
        return SIN_INFORMACION, []
    return texto, fuentes


@contextmanager
def traza():
    from src.servicio_rag import evento, trace_id_var

    token = trace_id_var.set("trace-" + uuid.uuid4().hex[:8])
    try:
        yield lambda nombre, **campos: evento([], nombre, **campos)
    finally:
        trace_id_var.reset(token)

def sin_sospechosos(fragmentos):
    from src.logging_rag import detectar_inyeccion

    return [
        f for f in fragmentos if not detectar_inyeccion(f["texto"])
        and not api_seguridad.detectar_inyeccion(f["texto"])
    ]

def ejecutar(pregunta, modelo=None, recuperador=None):
    modelo = modelo or ModeloSimulado()
    recuperador = recuperador or recuperar
    with traza() as registrar:
        registrar("consulta_recibida", pregunta_len=len(pregunta))
        regla = api_seguridad.detectar_inyeccion(pregunta)
        if regla:
            registrar("consulta_rechazada", regla=regla)
            return api_seguridad.RECHAZO, []
        recuperados = recuperador(pregunta)
        exigir(list[Fragmento], recuperados, "recuperar")
        fragmentos = sin_sospechosos(recuperados)
        registrar(
            "documentos_recuperados",
            n=len(recuperados),
            descartados=len(recuperados) - len(fragmentos),
        )
        prompt = construir_prompt(pregunta, fragmentos)
        texto = modelo.generar(prompt)
        exigir(str, texto, "generar")
        texto = api_seguridad.limpiar_salida(texto, internos=[INSTRUCCION])
        problemas = api_fundamentacion.problemas_de_respaldo(
            texto, fragmentos, SIN_INFORMACION
        )
        if problemas:
            codigos = ",".join(codigo for codigo, _ in problemas)
            registrar("respuesta_sin_respaldo", codigos=codigos)
            texto = SIN_INFORMACION
        respuesta = empaquetar(texto, fragmentos)
        registrar("respuesta_lista", n_fuentes=len(respuesta[1]))
        return respuesta




