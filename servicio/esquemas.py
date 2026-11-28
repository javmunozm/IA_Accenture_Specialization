from pydantic import BaseModel, ConfigDict, Field


class Consulta(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    pregunta: str = Field(
        min_length=3,
        max_length=500,
        description="Pregunta sobre la produccion de avisos, entre 3 y 500 caracteres.",
        examples=["Se puede pagar el video sin un borrador aprobado?"],
    )


class Respuesta(BaseModel):
    respuesta: str = Field(description="Texto de la respuesta.")
    fuentes: list[str] = Field(
        description="Documentos que la respaldan; vacia si no hay."
    )


class Cotizacion(BaseModel):
    guion_id: str = Field(description="Identificador del guion simulado.")
    escenas: int = Field(description="Cantidad de escenas del guion.")
    video_borrador_usd: float = Field(
        description="Costo de los clips de borrador, en dolares."
    )
    video_final_usd: float = Field(
        description="Costo de los clips finales, en dolares."
    )
    voz_usd: float = Field(description="Costo de la voz final, en dolares.")
    total_usd: float = Field(description="Costo total del aviso, en dolares.")


class CampoInvalido(BaseModel):
    campo: str = Field(description="Campo que no cumple la regla.")
    problema: str = Field(description="Que regla incumple.")

class ErrorRespuesta(BaseModel):
    codigo: str = Field(description="Codigo estable del error.")
    mensaje: str = Field(description="Explicacion legible del error.")
    campos: list[CampoInvalido] | None = Field(
        default=None, description="Detalle por campo, si aplica."
    )