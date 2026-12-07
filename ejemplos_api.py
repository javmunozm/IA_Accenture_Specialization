EJEMPLOS = [
    {
        "id": "E-01",
        "titulo": "El servicio esta listo",
        "metodo": "GET",
        "ruta": "/salud",
    },
    {
        "id": "E-02",
        "titulo": "Una pregunta que los documentos responden",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Se puede pagar el video sin un borrador aprobado?"},
    },
    {
        "id": "E-03",
        "titulo": "Una pregunta que los documentos no cubren",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Cuanto cobra la agencia por un aviso de radio?"},
    },
    {
        "id": "E-04",
        "titulo": "Falta el campo pregunta",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"question": "Se puede pagar sin borrador?"},
    },
    {
        "id": "E-05",
        "titulo": "Un guion que existe",
        "metodo": "GET",
        "ruta": "/guiones/GUI-1001/cotizacion",
    },
    {
        "id": "E-06",
        "titulo": "Un guion que no existe",
        "metodo": "GET",
        "ruta": "/guiones/GUI-9999/cotizacion",
    },
    {
        "id": "E-07",
        "titulo": "Un identificador mal formado",
        "metodo": "GET",
        "ruta": "/guiones/1001/cotizacion",
    },
    {
        "id": "E-08",
        "titulo": "El servicio pide un modelo que no esta disponible",
        "metodo": "GET",
        "ruta": "/salud",
        "entorno": {
            "SERVICIO_SIMULADO": "0",
            "PERMITIR_RESPALDO": "0",
            "GEMINI_API_KEY": None,
        },
    },
    {
        "id": "E-09",
        "titulo": "Una consulta cuando el modelo no esta disponible",
        "metodo": "POST",
        "ruta": "/consultas",
        "json": {"pregunta": "Se puede pagar el video sin un borrador aprobado?"},
        "entorno": {
            "SERVICIO_SIMULADO": "0",
            "PERMITIR_RESPALDO": "0",
            "GEMINI_API_KEY": None,
        },
    },
]

# Que significa cada campo de la respuesta de /salud.
SALUD_CAMPOS = {
    "estado": "ok si hay un modelo que pueda responder; error si no.",
    "modelo_activo": "Modelo que atiende ahora: simulado, real o "
    "respaldo. Con estado error, ninguno.",
    "entorno": "Valor de ENTORNO: desarrollo o produccion.",
    "modelo": "configurado si hay GEMINI_API_KEY; sin clave si no.",
    "motivo": "Solo con estado error: por que no hay modelo.",
}