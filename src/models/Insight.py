from sqlmodel import SQLModel, Field


class Insight(SQLModel):
    id: str | None = Field(default=None, primary_key=True)
    nombre: str
    modalidad: str
    sector: str
    origen: str
    Fecha_inicio_auditoria: str
    Fecha_terminacion_auditoria: str
    fecha_informe_final: str
    fecha_subbcripcion_plan_mejoramiento: str
    cantidad_auditores:str
    hallazgoz_fiscales:str
    cuantia_hallazgos_fiscales:str
    hallazgos_penales:str
    hallazgos_disciplinarios:str
    hallazgos_administrativos:str
    recursos_auditados:str
    vigencia_auditada:str