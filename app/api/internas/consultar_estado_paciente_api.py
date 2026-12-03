from fastapi import APIRouter, Header, HTTPException
from app.core.dependencias import estado_paciente_service

router = APIRouter(prefix="/api/v1/interno/pacientes", tags=["Servicios internos"])


@router.get(
    "/{id_paciente}/estado",
    summary="Consultar estado del paciente",
    responses={
        200: {"description": "Consulta de estado exitosa"},
        400: {"description": "El id del paciente no es válido"},
        403: {"description": "Acceso no permitido"},
        404: {"description": "Paciente no encontrado"},
    },
)
def consultar_estado_paciente(
    id_paciente: int,
    x_servicio_interno: str | None = Header(None, description="Debe ser: modulo-citas"),
):
    # Solo el módulo de citas puede consumir este servicio interno
    if x_servicio_interno != "modulo-citas":
        raise HTTPException(status_code=403, detail="Acceso no permitido")

    data = estado_paciente_service.consultar_estado(id_paciente)
    return {
        "mensaje": "Consulta de estado exitosa",
        "data": data,
        "success": True
    }
