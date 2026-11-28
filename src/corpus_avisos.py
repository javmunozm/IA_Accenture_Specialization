CORPUS_AVISOS = {
    "reglas_produccion": (
        "Ningun paso pagado se ejecuta sin un borrador gratuito aprobado "
        "por el cliente.\n"
        "El orden es fijo: guion, imagenes, voz de borrador, vista previa "
        "y, al final, el video.\n"
        "El video es siempre el ultimo paso, porque es el mas caro de repetir."
    ),
    "estrategia_costos": (
        "Un aviso se cotiza completo, no por clip: cada escena necesita su "
        "propio clip.\n"
        "Las escenas de hasta 5 segundos usan un clip de 5 segundos; las mas "
        "largas, uno de 10.\n"
        "Cada ronda de borrador cuesta un clip de borrador por escena; la "
        "version final se paga una sola vez."
    ),
    "guia_voz": (
        "La voz de borrador es gratuita y sirve para medir los tiempos de "
        "cada escena.\n"
        "La voz final se graba despues de aprobar el guion y se paga por "
        "cada mil caracteres.\n"
        "El registro se adapta al publico: cercano y con modismos para "
        "jovenes, neutro para un publico profesional."
    ),
    "patrones_imagen": (
        "Para animar una foto fija se usa un acercamiento lento, sin cortes "
        "bruscos.\n"
        "Un personaje que aparece en varias escenas usa la misma imagen de "
        "referencia en todas.\n"
        "Se generan tres variantes de borrador por escena y se elige una "
        "antes de pasar al video."
    ),
    "formatos_entrega": (
        "Cada aviso se entrega en formato vertical 9:16 y cuadrado 1:1.\n"
        "La voz final se mezcla al final, como un archivo aparte, sin musica "
        "de fondo salvo que el cliente la pida.\n"
        "Los archivos finales se nombran con el proyecto y un numero de "
        "version."
    ),
    "errores_proveedor": (
        "Si el proveedor de video responde sin saldo, no se reintenta: se "
        "avisa y se espera la recarga.\n"
        "Si bloquea un contenido, se cambia la imagen o el texto antes de "
        "volver a intentarlo.\n"
        "Nunca se reintenta a ciegas un error sin nombre: primero se "
        "identifica la causa."
    ),
}