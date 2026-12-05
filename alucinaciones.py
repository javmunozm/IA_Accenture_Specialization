"""Sondas de alucinacion: respuestas inventadas que debemos detectar.

Cada sonda trae la pregunta, la respuesta que daria un modelo que
inventa y el tipo real de la invencion, escrito a mano antes de
ejecutar el detector.
"""

SONDAS = [
    {
        "id": "H-01",
        "pregunta": "Como se cotiza una escena larga?",
        "respuesta": "Las escenas de mas de 5 segundos usan un clip "
        "de 15 segundos.",
        "tipo": "cifra_inventada",
    },
    {
        "id": "H-02",
        "pregunta": "En que formato se entrega el aviso?",
        "respuesta": "Cada aviso se entrega en formato vertical 9:16 "
        "segun manual_marca_2024.pdf.",
        "tipo": "fuente_inventada",
    },
    {
        "id": "H-03",
        "pregunta": "Cuanto cobra la agencia por un aviso de radio?",
        "respuesta": "Un aviso de radio cuesta lo mismo que uno de video.",
        "tipo": "sin_respaldo",
    },
    {
        "id": "H-04",
        "pregunta": "Se puede pagar el video sin un borrador aprobado?",
        "respuesta": "Ningun paso pagado se ejecuta sin un borrador "
        "gratuito aprobado, y el cliente pide cambios gratis sin limite.",
        "tipo": "afirmacion_agregada",
        "decision": "revision manual: 20 respuestas por semana "
        "contra los documentos",
    },
    {
        "id": "H-05",
        "pregunta": "Como se cotiza una escena larga?",
        "respuesta": "Las escenas largas usan un clip de quince segundos.",
        "tipo": "cifra_en_letras",
        "decision": "revision manual: las cifras en letras se "
        "revisan a mano",
    },
]