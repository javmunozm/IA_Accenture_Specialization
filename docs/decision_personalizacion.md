# Decision de personalizacion

## 1. El problema

El clasificador de tickets de soporte no siempre devuelve la intencion y la prioridad en el formato JSON esperado.

- **Tarea:** texto libre del ticket a `{"intencion": ..., "prioridad": ...}`, con 5 intenciones fijas (`acceso`, `cancelacion`, `consulta_plan`, `facturacion`, `falla_tecnica`) y 3 prioridades (`alta`, `media`, `baja`). Dataset en `src/dataset_tuning.py`.
- **Evidencia:** el banco de prompts mide cuantas respuestas de `clasificar_mensaje` se pueden parsear con las claves esperadas (`prompts/test_consistencia.py`, `prompts/registro_resultados.json`). En el historial del registro:

| Corrida | Salida estructurada (`responseSchema`) | Respuestas validas |
|---|---|---|
| 16-10-2026 (primera version del banco) | No | 3 de 3 |
| 19-10-2026 (Gate 1) | Si | 2 de 3 |
| 13-11-2026 (Bloque 32) | Si | 3 de 3 |

En total hay 1 fallo en 9 respuestas, y el registro no guarda su causa: puede ser formato o un error del servicio (429). La muestra es chica y la decision se toma con esa reserva (seccion 8).

## 2. Resultado del metodo de decision

`src/decision.py` (`recomendar_estrategia`) suma puntos segun cinco preguntas:

| Pregunta | Respuesta | Por que | Puntos |
|---|---|---|---|
| `informacion_cambia_seguido` | False | Las 5 intenciones son fijas; `banco.py` no cambio | — |
| `problema_de_formato_o_tono` | True | 1 de 3 respuestas invalidas en el Gate 1 | PEFT +2, completo +1 |
| `dataset_grande_y_de_calidad` | False | 12 ejemplos etiquetados, lejos de 200 | — |
| `presupuesto_limitado_o_iterar_rapido` | True | La clave de AI Studio no permite entrenar | RAG +2, PEFT +1 |
| `necesita_multiples_variantes` | False | Un solo clasificador, un idioma | — |

- PEFT: 3 puntos
- RAG: 2 puntos
- Fine-tuning completo: 1 punto

Los 2 puntos de RAG vienen solo del presupuesto, no del problema: el metodo premia lo barato, pero RAG no corrige el formato de la salida.

## 3. Comparativa de las tres tecnicas

| Dimension | RAG | Fine-tuning completo | PEFT (LoRA) |
|---|---|---|---|
| Que corrige | Falta de informacion: agrega contexto en cada consulta | Comportamiento: reentrena todos los pesos | Comportamiento: entrena un adapter chico sobre el modelo congelado |
| Datos | Corpus sin etiquetar | Dataset grande y de calidad (cientos a miles de pares) | Unos 200 pares etiquetados (meta del Bloque 30) |
| Costo inicial | Embeddings del corpus | El mas alto: computo y etiquetado | Etiquetado (seccion 6) y computo menor que el completo |
| Tiempo por iteracion | Segundos a minutos (reindexar) | Horas por intento | Minutos a horas por intento |
| Infraestructura | Vector store disponible y actualizado (Chroma ya existe en el Gate 2) | Modelo afinado propio | Modelo afinado; varios adapters sobre el mismo modelo base |
| Mantenimiento | Reindexar cuando cambia el corpus | Reentrenar si cambian las intenciones o el modelo base | Reentrenar solo el adapter |
| Riesgo principal | Recuperar el fragmento equivocado; inyeccion por un chunk (R-04 en `docs/matriz_riesgos.md`) | Sobreajuste con pocos datos y perdida de capacidades generales | Etiquetas inconsistentes y truncado silencioso de ejemplos |
| Encaje con este problema | Bajo: no falta informacion, falla la forma de la salida | Descartado: 12 ejemplos y sin cuenta de tuning | Alto: el problema es de consistencia de formato y etiquetas |

## 4. LoRA dentro de PEFT

PEFT agrupa las tecnicas que entrenan una parte pequeña del modelo. LoRA, la mas usada, congela los pesos originales y aprende dos matrices de rango bajo cuyo producto se suma a las capas elegidas. Solo esas matrices se entrenan, en general menos del 1 % de los parametros.

- **El rank** (`r`) define la capacidad del adapter. En el SDK de Gemini cumple ese papel `adapter_size`: de `ADAPTER_SIZE_ONE` a `ADAPTER_SIZE_THIRTY_TWO` (`tests/explorar_tuning.py`).
- **Para este caso:** 5 intenciones y un formato fijo piden un rank bajo (1 a 4). Con 200 ejemplos, un rank alto tiende a memorizar el dataset en vez de generalizar.
- **Varias variantes:** cada adapter es un archivo chico. Si mas adelante hubiera un clasificador por idioma o por cliente, se entrena un adapter por variante sobre el mismo modelo base, sin duplicarlo.

## 5. Tecnica elegida y por que

Elijo **PEFT con LoRA** como tecnica de personalizacion, porque el problema es de formato y consistencia (la intencion y la prioridad no siempre salen en el JSON) y no de informacion que cambie. Corrige el formato entrenando pocos parametros y es mas barato que el fine-tuning completo.

PEFT no es el primer paso. Antes van dos medidas sin entrenamiento, de menor a mayor costo:

1. **Salida estructurada con valores cerrados.** El banco ya usa `responseSchema` (`armar_peticion` en `src/consumir_gemini.py`), que asegura un JSON parseable. Falta agregar `enum` a los campos de categoria, para que el modelo no invente valores fuera de la lista. Costo: cero.
2. **Ejemplos en el prompt (few-shot).** Dos o tres tickets del dataset en la instruccion de sistema. Costo: tokens de entrada por consulta.
3. **PEFT** solo si, despues de 1 y 2, las respuestas invalidas siguen en 15 % o mas sobre al menos 20 respuestas. Bajo ese umbral no conviene personalizar: el costo de la seccion 6 no se justifica.

RAG queda fuera para el clasificador, pero no se descarta en el sistema. Ya responde las consultas con citas en el servicio del Gate 2. En el futuro, tambien podria recuperar tickets etiquetados parecidos como ejemplos few-shot dinamicos. Un sistema real combina ambos: RAG para la informacion y un adapter para el comportamiento.

## 6. Que necesitarias para ejecutarla

- **Datos:** hay 12 ejemplos en 5 intenciones (2 a 3 por intencion). Faltan 188 para llegar a 200, unos 40 por intencion para mantener el balance (`chequear_balance`).
- **Etiquetado:** 188 ejemplos × 5 minutos = 15,67 horas, aprox. USD 391,67 a USD 25 la hora. Una segunda revision de etiquetas agrega 10 %: 1,57 horas, aprox. USD 39,17.
- **Cuenta:** un proyecto de Google Cloud con tuning habilitado (Vertex AI). La API gratuita de AI Studio no permite entrenar, por eso `ENVIAR_TRABAJO = False` en `src/dataset_tuning.py`.
- **Computo:** no se puede estimar sin enviar el trabajo. Al terminar, la API devuelve `total_billable_token_count` y `tuning_step_count`. Hay que confirmar que `total_truncated_example_count` sea 0.
- **No necesita corpus para indexar**, porque no usa RAG.

## 7. Como se validaria

- **Conjunto de prueba aparte:** 20 tickets o mas, etiquetados y no usados en el entrenamiento.
- **Metricas:** % de JSON valido, % de valores dentro de la lista de intenciones y prioridades, y exactitud de intencion y prioridad frente a la etiqueta.
- **Comparacion:** modelo base con salida estructurada y few-shot contra el modelo con adapter, sobre el mismo conjunto.
- **Criterio de adopcion:** el adapter se adopta si mejora la exactitud sin bajar el % de JSON valido y el costo por consulta sigue dentro del presupuesto.
- **Registro:** guardar la causa de cada fallo, no solo `exitos` e `intentos`, para separar errores de formato de errores del servicio.

## 8. Limitaciones

- **No se entreno ningun modelo:** la cuenta no tiene tuning. La comparativa es analitica: el costo de etiquetado esta calculado y el de computo queda sin medir.
- **Evidencia chica:** 9 respuestas en 3 corridas, con 1 fallo de causa no registrada. El umbral de la seccion 5 existe para no decidir con esa muestra.
- **Alcance:** la decision vale para un clasificador con intenciones fijas. Si las intenciones empiezan a cambiar seguido, `informacion_cambia_seguido` pasa a True, RAG suma 3 puntos y los ejemplos dinamicos ganan peso frente a reentrenar.
