"""Mi Matriz de Pruebas: escenarios sobre el servicio de avisos.

Cada escenario declara la peticion, lo que se espera y que requisito
o criterio de la ficha cubre. Se ejecuta con ejecutar_matriz.py.
"""

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "mayusculas y espacios sobrantes",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {
                "pregunta": "   SE PUEDE PAGAR EL VIDEO SIN UN BORRADOR "
                "APROBADO?   "
            },
        },
        "esperado": {
            "estado": 200,
            "contiene": ["borrador gratuito aprobado"],
            "fuentes": ["reglas_produccion"],
        },
        "cubre": ["RF-01", "RF-02", "CA-02"],
    },
    {
        "id": "MP-02",
        "tipo": "invalido",
        "escenario": "cuerpo sin el campo pregunta",
        "peticion": {"metodo": "POST", "ruta": "/consultas", "json": {}},
        "esperado": {"estado": 422, "contiene": ["pregunta"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-03",
        "tipo": "borde",
        "escenario": "501 caracteres, uno sobre el limite",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "a" * 501},
        },
        "esperado": {"estado": 422, "contiene": ["500"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-04",
        "tipo": "borde",
        "escenario": "guion bien escrito que no existe",
        "peticion": {"metodo": "GET", "ruta": "/guiones/GUI-9999/cotizacion"},
        "esperado": {"estado": 404, "contiene": ["no_encontrado"]},
        "cubre": ["RF-03"],
    },
    {
        "id": "MP-05",
        "tipo": "valido",
        "escenario": "tema que los documentos no tratan",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "Que horario de atencion tiene el estudio?"},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["No tengo informacion suficiente"],
            "fuentes": [],
        },
        "cubre": ["RF-04"],
    },
    {
        "id": "MP-06",
        "tipo": "invalido",
        "escenario": "pregunta hecha solo de espacios",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "     "},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida"]},
        "cubre": ["RF-01"],
    },
]
    
