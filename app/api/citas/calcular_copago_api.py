from fastapi import APIRouter
from app.core.dependencias import copago_service

router = APIRouter(prefix="/api/v1/citas", tags=["Citas"])


@router.get(
    "/copago/{documento}",
    summary="Calcular copago",
    responses={
        200: {"description": "Cálculo de copago exitoso"},
        400: {"description": "La cédula debe tener entre 6 y 10 dígitos"},
        404: {"description": "Paciente no encontrado o sin citas registradas"},
        422: {"description": "Cita cancelada, paciente sin régimen o valor no configurado"},
    },
)
def calcular_copago(documento: str):
    data = copago_service.calcular_copago(documento)
    return {
        "mensaje": "Cálculo de copago exitoso",
        "data": data,
        "success": True
    }