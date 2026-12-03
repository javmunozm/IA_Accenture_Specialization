# Plan de pruebas parciales

| Componente | Entrada | Salida | Doble | Archivo | Defecto introducido | Detectado |
|---|---|---|---|---|---|---|
| recuperar | pregunta (texto) | lista de {fuente, texto} | ninguno | tests/parciales/test_recuperar.py | clave texto renombrada a contenido | si |
| construir_prompt | pregunta y fragmentos | texto del prompt | fragmentos escritos a mano | tests/parciales/test_prompt.py | el prompt pierde el contexto | si |
| generar (modelo) | texto del prompt | texto de la respuesta | modelo simulado, prompts escritos a mano | tests/parciales/test_modelo.py | devuelve una lista en lugar de un texto | si |
| empaquetar | texto y fragmentos | pareja (texto, fuentes sin repetir) | fragmentos escritos a mano | tests/parciales/test_empaquetar.py | repite las fuentes | si |
| configuracion | variables de entorno | entorno, clave, estado del modelo | monkeypatch con valores falsos | tests/parciales/test_config.py | pedir la clave sin ella ya no falla | si |
| cotizador | identificador de guion | desglose o None | ninguno: datos simulados | tests/parciales/test_cotizar.py | un guion inexistente se cotiza como guion vacio | si |