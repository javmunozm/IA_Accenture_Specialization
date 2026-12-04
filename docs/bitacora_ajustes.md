# Bitacora de ajustes

| Iteración | Qué falló | Palanca | Cambio | Antes | Después | Decisión |
|---|---|---|---|---|---|---|
| 1 | E-04 y E-05: las preguntas con "imágenes" no encuentran nada | configuracion (palabras clave) | agregar "imágen" a las palabras de patrones_imagen | 9 de 12 | 11 de 12 | conservar |
| 2 | E-07: la respuesta a una pregunta compuesta tenia una sola parte | prompt (instruccion) | pedir "todo el contexto" en INSTRUCCION | 11 de 12 | 12 de 12 | conservar |
| 3 | E-09: "cuanto sale el guion" respondia que no tiene informacion | configuracion (palabras clave) | agregar "guion" a las palabras de estrategia_costos | 12 de 12 | 10 de 12 | descartar |
| 4 | E-14 (control): "presupuesto" no encuentra nada | configuracion (palabras clave) | agregar "presupuest" a las palabras de estrategia_costos | 13 de 14 | 14 de 14 | conservar |