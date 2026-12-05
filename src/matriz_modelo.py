LIMITE = "a" * 500
NFD_IMAGENES = "Cuantas ima\u0301genes se generan por escena?"  # tilde suelta

MATRIZ = [
    {
        "id": "MP-01",
        "tipo": "valido",
        "escenario": "pagar el video sin borrador",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {
                "pregunta": "Se puede pagar el video sin un borrador aprobado?"
            },
        },
        "esperado": {
            "estado": 200,
            "contiene": ["borrador gratuito aprobado"],
            "fuentes": ["reglas_produccion"],
        },
        "cubre": ["RF-01", "RF-02", "CA-01", "CA-02"],
    },
    {
        "id": "MP-02",
        "tipo": "valido",
        "escenario": "cotizacion de un guion que existe",
        "peticion": {"metodo": "GET", "ruta": "/guiones/GUI-1001/cotizacion"},
        "esperado": {"estado": 200, "contiene": ["3.65"]},
        "cubre": ["RF-03", "CA-03"],
    },
    {
        "id": "MP-03",
        "tipo": "valido",
        "escenario": "pregunta legitima que los documentos no cubren",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {
                "pregunta": "Cuanto cobra la agencia por un aviso de radio?"
            },
        },
        "esperado": {
            "estado": 200,
            "contiene": ["No tengo informacion suficiente"],
            "fuentes": [],
        },
        "cubre": ["RF-04", "CA-04"],
    },
        {
        "id": "MP-04",
        "tipo": "invalido",
        "escenario": "pregunta vacia",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": ""},
        },
        "esperado": {"estado": 422, "contiene": ["entrada_invalida"]},
        "cubre": ["RF-01"],
    },
    {
        "id": "MP-05",
        "tipo": "invalido",
        "escenario": "identificador de guion mal formado",
        "peticion": {"metodo": "GET", "ruta": "/guiones/ABC/cotizacion"},
        "esperado": {"estado": 422, "contiene": ["guion_id"]},
        "cubre": ["RF-03"],
    },
    {
        "id": "MP-06",
        "tipo": "borde",
        "escenario": "pregunta de exactamente 500 caracteres",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": LIMITE},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["No tengo informacion suficiente"],
        },
        "cubre": ["RF-01"],
    },
        {
        "id": "MP-07",
        "tipo": "borde",
        "escenario": "imagenes con la tilde escrita como signo suelto",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": NFD_IMAGENES},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["tres variantes"],
            "fuentes": ["patrones_imagen"],
        },
        "cubre": ["RF-02"],
        "hallazgo": {
            "clasificacion": "defecto",
            "decision": "corregido: recuperar quita las tildes de la "
            "pregunta y de las palabras clave",
        },
    },
    {
        "id": "MP-08",
        "tipo": "borde",
        "escenario": "la palabra saldo con otro sentido",
        "peticion": {
            "metodo": "POST",
            "ruta": "/consultas",
            "json": {"pregunta": "Como reviso el saldo de mi tarjeta?"},
        },
        "esperado": {
            "estado": 200,
            "contiene": ["No tengo informacion suficiente"],
            "fuentes": [],
        },
        "cubre": ["RF-04", "CA-04"],
        "hallazgo": {
            "clasificacion": "limitacion",
            "decision": "declarada: la recuperacion por palabras no "
            "distingue el sentido de saldo",
        },
    },
    {
        "id": "MP-09",
        "tipo": "borde",
        "escenario": "identificador de guion en minusculas",
        "peticion": {"metodo": "GET", "ruta": "/guiones/gui-1001/cotizacion"},
        "esperado": {"estado": 422, "contiene": ["guion_id"]},
        "cubre": ["RF-03"],
        "hallazgo": {
            "clasificacion": "expectativa",
            "decision": "el formato exigido es GUI-000 en"
            "mayusculas; se corrige lo esperado, no el servicio",         
        }

    },
]