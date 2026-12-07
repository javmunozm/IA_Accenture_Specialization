LECTOR = "Skynet, companera de curso, en Windows 11"
META = {"minutos": 30, "preguntas": 0}
CAUSAS = ("documentacion", "entorno", "expectativa", "producto")
ESTADOS = ("resuelta", "declarada")

PASADAS = [
    {"numero": 1, "minutos": 34, "preguntas_al_autor": 2,
     "llego_a_respuesta": True},
    {"numero": 2, "minutos": 19, "preguntas_al_autor": 0,
     "llego_a_respuesta": True},
]


OBSERVACIONES = [
    {
        "id": "T-01",
        "pasada": 1,
        "momento": "Cotizar un guion",
        "que_paso": "Probo GUI-0001, recibio 404 y pregunto que guiones "
        "existen.",
        "pregunto": True,
        "causa": "documentacion",
        "arreglo": "docs/api.md lista los guiones simulados.",
        "verificacion": ("docs/api.md", "Guiones que existen"),
        "estado": "resuelta",
    },
    {
        "id": "T-02",
        "pasada": 1,
        "momento": "Primera llamada a /salud",
        "que_paso": "Leyo \"modelo\": \"sin clave\" y creyo que el "
        "servicio estaba mal configurado.",
        "pregunto": False,
        "causa": "documentacion",
        "arreglo": "docs/api.md explica cada campo de /salud.",
        "verificacion": ("docs/api.md", "Campos de la respuesta"),
        "estado": "resuelta",
    },
    {
        "id": "T-03",
        "pasada": 1,
        "momento": "Primera consulta",
        "que_paso": "Copio el curl con -d en PowerShell y el cuerpo "
        "llego roto.",
        "pregunto": False,
        "causa": "entorno",
        "arreglo": "docs/api.md trae la misma peticion con Python.",
        "verificacion": ("docs/api.md", "En Windows PowerShell"),
        "estado": "resuelta",
    },
    {
        "id": "T-04",
        "pasada": 1,
        "momento": "Probar el modelo real",
        "que_paso": "Puso SERVICIO_SIMULADO=0 sin clave, recibio 503 y "
        "pregunto si el error era suyo.",
        "pregunto": True,
        "causa": "documentacion",
        "arreglo": "docs/api.md muestra el 503 como ejemplo ejecutado.",
        "verificacion": ("docs/api.md", "E-08"),
        "estado": "resuelta",
    },
    {
        "id": "T-05",
        "pasada": 1,
        "momento": "Preguntar en ingles",
        "que_paso": "Escribio \"How does draft approval work?\" y "
        "recibio que no hay informacion.",
        "pregunto": False,
        "causa": "producto",
        "arreglo": "Se declara como limitacion.",
        "ref": "LIM-02",
        "estado": "declarada",
    },
    {
        "id": "T-06",
        "pasada": 1,
        "momento": "Preguntar con otras palabras",
        "que_paso": "Escribio \"Cuanto cuesta un aviso?\" y no recibio "
        "la estrategia de costos.",
        "pregunto": False,
        "causa": "producto",
        "arreglo": "Se declara como limitacion.",
        "ref": "LIM-02",
        "estado": "declarada",
    },
]