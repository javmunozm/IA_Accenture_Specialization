from langchain_chroma import Chroma
from langchain_core.embeddings import DeterministicFakeEmbedding

corpus = [
    "El cliente reintenta hasta 3 veces ante un TimeoutError, con espera creciente.",
    "Los errores de autenticacion nunca se reintentan: fallan de inmediato con un "  # noqa: ISC004
    "ValueError.",
    "El costo de cada llamada se calcula a partir de totalTokenCount y la tarifa "  # noqa: ISC004
    "vigente por cada 1000 tokens.",
    "El agente de la Unidad 2.4 decide por si mismo que herramienta usar, segun la "  # noqa: ISC004
    "descripcion de cada una.",
    "Las pruebas unitarias del cliente usan mocks, de forma que la suite completa "  # noqa: ISC004
    "corre en menos de un segundo.",
]
metadatas = [{"fuente": f"doc{i}.md"} for i in range(len(corpus))]

fake_emb = DeterministicFakeEmbedding(size=16)
vectorstore_demo = Chroma.from_texts(
    corpus, embedding=fake_emb, metadatas=metadatas, collection_name="demo_similarity"
)

resultados = vectorstore_demo.similarity_search(
    "que pasa si la conexion tarda demasiado", k=3
)
for i, r in enumerate(resultados, 1):
    print(i, r.page_content[:55], "|", r.metadata)

resultados_con_score = vectorstore_demo.similarity_search_with_score(
    "que pasa si la conexion tarda demasiado", k=3
)
for doc_, score in resultados_con_score:
    print(round(score, 4), doc_.page_content[:50])

retriever = vectorstore_demo.as_retriever(search_kwargs={"k": 2})
resultados = retriever.invoke("cuanto cuesta cada llamada")
for r in resultados:
    print(r.page_content, "|", r.metadata)