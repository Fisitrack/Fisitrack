from fastapi import APIRouter, status

from app.domain.models import SesionCreate
from app.core.dependencias import sesion_service

router = APIRouter(prefix="/api/v1/sesiones", tags=["Sesiones"])


# HU-023: Registrar sesión y asistencia
@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"description": "Sesión registrada", "content": {"application/json": {"example": {
            "mensaje": "Sesión registrada exitosamente",
            "data": {"idSesion": 201, "idCita": 501, "asistencia": True}, "success": True}}}},
        400: {"description": "Motivo no enviado", "content": {"application/json": {"example": {
            "mensaje": "El motivo de inasistencia es obligatorio", "data": None, "success": False}}}},
        404: {"description": "Cita no encontrada", "content": {"application/json": {"example": {
            "mensaje": "Cita no encontrada", "data": None, "success": False}}}},
        409: {"description": "Sesión duplicada", "content": {"application/json": {"example": {
            "mensaje": "La cita ya tiene una sesión registrada", "data": None, "success": False}}}},
        422: {"description": "Cita cancelada", "content": {"application/json": {"example": {
            "mensaje": "No se puede registrar una sesión en una cita cancelada", "data": None, "success": False}}}},
    },
)
def registrar_sesion(data: SesionCreate):
    s = sesion_service.registrar_sesion(data)
    return {
        "mensaje": "Sesión registrada exitosamente",
        "data": {"idSesion": s.idSesion, "idCita": s.idCita, "asistencia": s.asistencia},
        "success": True
    }