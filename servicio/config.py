import os

from dotenv import load_dotenv

load_dotenv()


class ConfiguracionIncompleta(RuntimeError):
    """Falta una variable de entorno obligatoria."""


def entorno():
    return os.environ.get("ENTORNO", "desarrollo")


def modo_simulado():
    return os.environ.get("SERVICIO_SIMULADO", "1") == "1"

def modelo_pedido():
    return "simulado" if modo_simulado() else "real"

def respaldo_permitido():
    return os.environ.get("PERMITIR_RESPALDO", "0") == "1"


def modelo_configurado():
    return bool(os.environ.get("GEMINI_API_KEY"))


def clave_modelo():
    clave = os.environ.get("GEMINI_API_KEY")
    if not clave:
        raise ConfiguracionIncompleta(
            "Falta la variable de entorno GEMINI_API_KEY."
        )
    return clave