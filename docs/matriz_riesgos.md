# Matriz de riesgos

Servicio RAG del Gate 2 (`src/servicio_rag.py`) y el agente de soporte (`src/agente_completo.py`). La matriz sale de `src/matriz_riesgos.py` (Bloque 32): `py -m src.matriz_riesgos` imprime el mismo orden y las mismas categorías.

## Escala

- **Probabilidad** (1 a 5): 1 = casi imposible con lo que hay hoy, 5 = ya ocurre.
- **Impacto** (1 a 5): 1 = molestia sin consecuencias, 5 = pérdida de dinero, de datos o de la clave.
- **Puntaje** = probabilidad × impacto. **Categoría:** CRÍTICO 15 o más, ALTO 9 a 14, MEDIO 4 a 8, BAJO menos de 4 (`categoria_riesgo`).
- **Al límite:** si subir o bajar un punto de probabilidad o de impacto cambia la categoría (`esta_en_el_limite`), otra persona revisa la estimación.

## Matriz

| ID | Riesgo | Prob. | Impacto | Puntaje | Categoría | Mitigación | Estado | Supervisión humana |
|---|---|---|---|---|---|---|---|---|
| R-01 | El registro de consultas guarda la pregunta completa en `docs/registros_latencia_costo.jsonl`, que está versionado en GitHub | 4 | 3 | 12 | ALTO | `servicio_rag.py` registra solo `pregunta_len` (Bloque 31); falta aplicar lo mismo en `registro_rag.py`, que todavía guarda el campo `pregunta` | Parcial | Revisar `git diff --staged` de `docs/*.jsonl` antes de cada `git push` |
| R-02 | El agente ejecuta `generar_reembolso` sin aprobación humana | 2 | 5 | 10 | ALTO | `esperar_aprobacion` con límite de 300 s (sin respuesta = no aprobado) y `registro_aprobaciones` (Bloque 23, `agente_supervision.py`) | Mitigado | Aprobación s/n en consola antes de cada reembolso (ver `docs/limites_autonomia_agente.md`) |
| R-03 | La respuesta RAG trae una cita inventada o que no está en el contexto recuperado | 3 | 3 | 9 | ALTO | `extraer_citas` marca `Cita invalida / no encontrada` (Bloque 26); Precision@k y Recall@k de la recuperación (Bloque 27, `docs/resultados_metricas.json`) | Detectado, no prevenido | Una persona revisa la respuesta antes de usarla cuando hay una cita inválida |
| R-04 | Se activa una versión nueva de `PROMPT_TEMPLATE` sin revisar el cambio | 3 | 3 | 9 | ALTO | `RegistroDePrompts` con huella SHA-256 y `diff_prompts` (Bloque 32, `registro_prompts.py`) | Mitigado | `interrupt` de `grafo_supervision.py`: una persona aprueba la huella nueva antes de activarla |
| R-05 | Inyección de prompt a través de un chunk recuperado: `PROMPT_TEMPLATE` mezcla instrucciones y contexto | 2 | 4 | 8 | MEDIO | `detectar_inyeccion` (Bloque 31, `logging_rag.py`) y `filtrar_documentos_sospechosos`, que descarta el chunk y registra el evento `documentos_descartados` | Mitigado | Revisar los eventos `documentos_descartados` en la auditoría |
| R-06 | Un error 429 de la capa gratuita corta la indexación o la respuesta | 4 | 2 | 8 | MEDIO | `con_reintentos` con espera creciente (Bloque 25, `indexar_corpus.py`) y `PAUSA_SEGUNDOS` entre llamadas | Mitigado | No requiere |
| R-07 | La API key se filtra en el repositorio o en la URL de la petición | 1 | 5 | 5 | MEDIO | `.env` fuera del repositorio (`.gitignore`), lectura con `python-dotenv` y header `x-goog-api-key` (Bloques 5 a 7, `consumir_gemini.py`) | Mitigado | No requiere |

## Lectura

- No hay riesgos CRÍTICOS. Los cuatro ALTOS tienen un punto de supervisión humana; R-01 es el único con la mitigación a medias.
- Los siete riesgos quedan **al límite**: con un punto más de probabilidad o de impacto cambian de categoría. Por eso la estimación se revisa con otra persona y se vuelve a calcular cuando cambia el servicio.
- R-03 se detecta pero no se previene: la cita inválida aparece en la respuesta y la marca solo avisa.
