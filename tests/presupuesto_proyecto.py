import tests.presupuesto_alcance as pa

pa.HORAS_DISPONIBLES = 20

mi_lista = [
    {"id": "RF-01", "horas": 2, "capa": "api",
     "nombre": "Endpoint de consulta con respuesta en JSON",
     "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-02", "horas": 2, "capa": "rag",
     "nombre": "Corpus de produccion indexado y respuesta con fuente citada",
     "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-03", "horas": 1, "capa": "api",
     "nombre": "Cotizacion de un guion simulado con reglas de precio",
     "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RF-04", "horas": 1, "capa": "rag",
     "nombre": "Respuesta sin informacion suficiente en vez de inventar",
     "tipo": "imprescindible", "novedad": False, "sistema_real": False},
    {"id": "RNF-03", "horas": 2, "capa": "contenedor",
     "nombre": "Contenedor que levanta el servicio con un comando",
     "tipo": "imprescindible", "novedad": True, "sistema_real": False},
    {"id": "RF-05", "horas": 2, "capa": "otra",
     "nombre": "Aprobacion humana de una cotizacion",
     "tipo": "deseable", "novedad": False, "sistema_real": False},
    {"id": "RF-06", "horas": 12, "capa": "otra",
     "nombre": "Interfaz web con historial",
     "tipo": "deseable", "novedad": True, "sistema_real": False},
    {"id": "RF-07", "horas": 6, "capa": "otra",
     "nombre": "Generar el video con la API pagada del proveedor",
     "tipo": "deseable", "novedad": True, "sistema_real": True},
]

pa.informe(mi_lista)