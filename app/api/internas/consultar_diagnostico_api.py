from fastapi import APIRouter, Header, HTTPException, status

from app.core.dependencias import diagnostico_service

router = APIRouter(prefix="/api/v1/interno/pacientes", tags=["Servicios internos"])

CLAVE_MODULO_RUTINAS = "modulo-rutinas"


# HU-036: Consultar diagnóstico del paciente (servicio interno)
@router.get(
    "/{id_paciente}/diagnostico",
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "Consulta exitosa", "content": {"application/json": {"example": {
            "mensaje": "Consulta de diagnóstico exitosa",
            "data": {"idPaciente": 101, "nombrePaciente": "Ana María Gómez",
                     "diagnostico": "Esguince de rodilla grado II",
                     "contraindicaciones": ["EQUILIBRIO"],
                     "antecedentes": ["2026-08-15: Dolor en la rodilla derecha (Centro de Fisioterapia Salud Activa)"]},
            "success": True}}}},
        400: {"description": "Id inválido", "content": {"application/json": {"example": {
            "mensaje": "El id del paciente no es válido", "data": None, "success": False}}}},
        403: {"description": "Acceso no permitido", "content": {"application/json": {"example": {
            "mensaje": "Acceso no permitido", "data": None, "success": False}}}},
        404: {"description": "Paciente o diagnóstico no encontrado", "content": {"application/json": {"example": {
            "mensaje": "El paciente no tiene un diagnóstico registrado", "data": None, "success": False}}}},
    },
)
def consultar_diagnostico(id_paciente: int,
                          x_servicio_interno: str | None = Header(None)):
    # Solo el módulo de rutinas puede consultar este servicio
    if x_servicio_interno != CLAVE_MODULO_RUTINAS:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Acceso no permitido")
    data = diagnostico_service.consultar_diagnostico(id_paciente)
    return {"mensaje": "Consulta de diagnóstico exitosa", "data": data, "success": True}