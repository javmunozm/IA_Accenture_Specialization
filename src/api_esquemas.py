from pydantic import BaseModel, Field


class Consulta(BaseModel):
    pregunta: str = Field(
        description="Pregunta sobre la produccion de avisos.",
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