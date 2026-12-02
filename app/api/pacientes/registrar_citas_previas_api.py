from fastapi import APIRouter, status

from app.domain.models import CitaPreviaCreate
from app.core.dependencias import cita_previa_service

router = APIRouter(prefix="/api/v1/pacientes", tags=["Pacientes"])


# HU-028: Registrar las citas de fisioterapia previas del paciente
@router.post(
    "/{id_paciente}/citas-previas",
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"description": "Cita previa registrada", "content": {"application/json": {"example": {
            "mensaje": "Cita previa registrada exitosamente",
            "data": {"idCitaPrevia": 401, "idPaciente": 101, "fechaCita": "2026-08-15"},
            "success": True}}}},
        400: {"description": "Datos inválidos o incompletos", "content": {"application/json": {"example": {
            "mensaje": "La fecha y el motivo son obligatorios", "data": None, "success": False}}}},
        404: {"description": "Paciente no encontrado", "content": {"application/json": {"example": {
            "mensaje": "Paciente no encontrado", "data": None, "success": False}}}},
        422: {"description": "Paciente inactivo", "content": {"application/json": {"example": {
            "mensaje": "El paciente no está activo", "data": None, "success": False}}}},
    },
)
def registrar_cita_previa(id_paciente: int, data: CitaPreviaCreate):
    cp = cita_previa_service.registrar_cita_previa(id_paciente, data)
    return {
        "mensaje": "Cita previa registrada exitosamente",
        "data": {"idCitaPrevia": cp.idCitaPrevia, "idPaciente": cp.idPaciente,
                 "fechaCita": cp.fechaCita.isoformat(), "motivo": cp.motivo,
                 "lugar": cp.lugar, "observaciones": cp.observaciones,
                 "fechaRegistro": cp.fechaRegistro.isoformat()},
        "success": True
    }