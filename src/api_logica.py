import os

from src import api_config, api_cadena
from src.corpus_avisos import CORPUS_AVISOS

PRECIOS = {  # en dolares, simulados
    "clip_borrador": 0.14,
    "clip_final_5s": 0.49,
    "clip_final_10s": 0.98,
    "voz_por_1000_caracteres": 0.30,
}

GUIONES = {  # duracion de cada escena en segundos
    "GUI-1001": {"escenas": [5, 5, 8, 5], "rondas_borrador": 2,
                 "caracteres_voz": 280},
    "GUI-1002": {"escenas": [4, 6, 10], "rondas_borrador": 1,
                 "caracteres_voz": 190},
}

SIN_GUION = {"escenas": [], "rondas_borrador": 0, "caracteres_voz": 0}
COLECCION_AVISOS = "corpus_avisos"

_dependencias = None


def _obtener_dependencias():
    global _dependencias
    if _dependencias is None:
        # if api_config.modo_simulado():
        #     from src.recuperador_simulado import (
        #         ModeloQueCita,
        #         RecuperadorSimulado,
        #     )

        #     _dependencias = (
        #         RecuperadorSimulado(CORPUS_AVISOS),
        #         ModeloQueCita(),
        #         "indice_simulado",
        #     )
        #     return _dependencias
        
        api_config.clave_modelo()
        from langchain_chroma import Chroma

        from src.cadena_tres_pasos import construir_modelo
        from src.indexar_corpus import CARPETA_VECTORSTORE, crear_embeddings
        from src.servicio_rag import K, actualizar_indice

        vectorstore = Chroma(
            collection_name=COLECCION_AVISOS,
            embedding_function=crear_embeddings(),
            persist_directory=CARPETA_VECTORSTORE,
        )
        estado_indice, _ = actualizar_indice(vectorstore, corpus=CORPUS_AVISOS)
        retriever = vectorstore.as_retriever(search_kwargs={"k": K})
        _dependencias = (retriever, construir_modelo(), estado_indice)
    return _dependencias


def responder(pregunta):
    if api_config.modo_simulado():
        return api_cadena.ejecutar(pregunta)
    from src.servicio_rag import responder as responder_rag

    retriever, llm, estado_indice = _obtener_dependencias()
    resultado = responder_rag(pregunta, retriever, llm, estado_indice)
    return resultado["respuesta"], resultado["fuentes"]


def cotizar(guion_id):
    guion = GUIONES.get(guion_id)
    if guion is None:
        return None
    escenas = guion["escenas"]
    largas = sum(1 for duracion in escenas if duracion > 5)
    cortas = len(escenas) - largas
    borrador = (
        len(escenas) * guion["rondas_borrador"] * PRECIOS["clip_borrador"]
    )
    final = (
        cortas * PRECIOS["clip_final_5s"]
        + largas * PRECIOS["clip_final_10s"]
    )
    voz = guion["caracteres_voz"] / 1000 * PRECIOS["voz_por_1000_caracteres"]
    return {
        "escenas": len(escenas),
        "video_borrador_usd": round(borrador, 2),
        "video_final_usd": round(final, 2),
        "voz_usd": round(voz, 2),
        "total_usd": round(borrador + final + voz, 2),
    }