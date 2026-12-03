import sys

from src import api_cadena


def forma(valor):
    if isinstance(valor, list):
        claves = sorted(
            {k for e in valor if isinstance(e, dict) for k in e}
        )
        return f"lista de {len(valor)} elemento(s), claves {claves}"
    return f"{type(valor).__name__}: {str(valor)[:45]!r}"


def paso(nombre, funcion, *args):
    try:
        resultado = funcion(*args)
    except Exception as error:  # noqa: BLE001
        print(f"FALLA {nombre} -> {type(error).__name__}: {error}")
        raise SystemExit(1)
    print(f"ok    {nombre} -> {forma(resultado)}")
    return resultado


def main(pregunta):
    modelo = api_cadena.ModeloSimulado()
    fragmentos = paso("recuperar", api_cadena.recuperar, pregunta)
    prompt = paso(
        "construir_prompt",
        api_cadena.construir_prompt,
        pregunta,
        fragmentos,
    )
    texto = paso("generar", modelo.generar, prompt)
    paso("empaquetar", api_cadena.empaquetar, texto, fragmentos)


if __name__ == "__main__":
    main(
        " ".join(sys.argv[1:])
        or "Se puede pagar el video sin un borrador aprobado?"
    )