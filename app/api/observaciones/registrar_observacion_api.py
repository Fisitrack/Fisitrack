from fastapi import APIRouter, status

from app.domain.models import ObservacionClinicaCreate
from app.core.dependencias import observacion_service

router = APIRouter(prefix="/api/v1/observaciones-clinicas", tags=["Observaciones clínicas"])


# HU-025: Registrar observaciones clínicas del paciente en cada sesión
@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"description": "Observación registrada", "content": {"application/json": {"example": {
            "mensaje": "Observación clínica registrada exitosamente",
            "data": {"idObservacion": 301, "idPaciente": 101, "fecha": "2026-12-02",
                     "datos_sesion": {"nivel_dolor": 4,
                                      "movilidad": "Flexión de rodilla hasta 100 grados",
                                      "descripcion": "Mejoría respecto a la sesión anterior"},
                     "observaciones": "Se recomienda mantener la intensidad actual de la rutina"},
            "success": True}}}},
        400: {"description": "Datos inválidos o incompletos", "content": {"application/json": {"example": {
            "mensaje": "El nivel de dolor debe estar entre 0 y 10", "data": None, "success": False}}}},
        404: {"description": "Paciente no encontrado", "content": {"application/json": {"example": {
            "mensaje": "Paciente no encontrado", "data": None, "success": False}}}},
        422: {"description": "Sin tratamiento activo", "content": {"application/json": {"example": {
            "mensaje": "El paciente no tiene un tratamiento activo", "data": None, "success": False}}}},
    },
)
def registrar_observacion(data: ObservacionClinicaCreate):
    o = observacion_service.registrar_observacion(data)
    return {
        "mensaje": "Observación clínica registrada exitosamente",
        "data": {
            "idObservacion": o.idObservacion,
            "idPaciente": o.idPaciente,
            "fecha": o.fecha.isoformat(),
            "datos_sesion": o.datos_sesion.model_dump(),
            "observaciones": o.observaciones
        },
        "success": True
    }