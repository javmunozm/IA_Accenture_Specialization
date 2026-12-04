from src import api_config
from src.api_cadena import (
    SIN_INFORMACION,
    ModeloSimulado,
    lineas_de_contexto,
)

# El cliente de Gemini (construir_modelo) esta integrado y probado.
CLIENTE_INTEGRADO = True


class ModeloNoDisponible(RuntimeError):
    """El modelo pedido no puede responder ahora."""


def con_gemini(operacion):
    try:
        return operacion()
    except Exception as error:  # noqa: BLE001
        motivo = f"Gemini no respondio ({type(error).__name__})"
        raise ModeloNoDisponible(motivo) from None


class ModeloReal:

    nombre = "real"

    @staticmethod
    def motivo_no_disponible():
        if not api_config.modelo_configurado():
            return "falta GEMINI_API_KEY"
        if not CLIENTE_INTEGRADO:
            return "el cliente de Gemini aun no esta integrado"
        return None

    def generar(self, prompt):
        motivo = self.motivo_no_disponible()
        if motivo:
            raise ModeloNoDisponible(motivo)
        if not lineas_de_contexto(prompt):
            return SIN_INFORMACION
        from src.cadena_tres_pasos import construir_modelo
        from src.registro_rag import calcular_costo_usd, medir
        from src.servicio_rag import evento

        tiempos = {}
        with medir(tiempos, "generacion"):
            mensaje = con_gemini(lambda: construir_modelo().invoke(prompt))
        tokens = dict(mensaje.usage_metadata or {})
        evento(
            [],
            "consumo_llm",
            input_tokens=tokens.get("input_tokens"),
            output_tokens=tokens.get("output_tokens"),
            costo_usd=calcular_costo_usd(tokens),
            tiempos_ms={k: round(s * 1000, 2) for k, s in tiempos.items()},
        )
        return mensaje.text.strip()


class ModeloRespaldo(ModeloSimulado):

    nombre = "respaldo"


def elegir_modelo():
    if api_config.modelo_pedido() != "real":
        return ModeloSimulado()
    motivo = ModeloReal.motivo_no_disponible()
    if motivo is None:
        return ModeloReal()
    if api_config.respaldo_permitido():
        return ModeloRespaldo()
    raise ModeloNoDisponible(motivo)