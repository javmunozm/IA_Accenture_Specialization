import re


from langchain_core.documents import Document
from langchain_core.messages import AIMessage

MINIMO_COMUNES = 2
MAXIMO_DOCUMENTOS = 3

def palabras_clave(texto):
    return {p for p in re.findall(r"\w+", texto.lower()) if len(p) > 4}

class RecuperadorSimulado:
    def __init__(self, corpus):
        self.corpus = corpus

    def invoke(self, pregunta):
        buscadas = palabras_clave(pregunta)
        puntajes = []
        for fuente, texto in self.corpus.items():
            comunes = len(buscadas & palabras_clave(texto))
            if comunes >= MINIMO_COMUNES:
                puntajes.append((-comunes, fuente))
        return [
            Document(page_content=self.corpus[f], metadata={"fuente": f})
            for _, f in sorted(puntajes)[:MAXIMO_DOCUMENTOS]
        ]

class ModeloQueCita:
    def invoke(self, prompt):
        linea = re.search(r"^\[1\] (.+)$", prompt, re.MULTILINE).group(1)
        return AIMessage(
            content=f"{linea} [1]",
            usage_metadata={
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0,
            }
        )