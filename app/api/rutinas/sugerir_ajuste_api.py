from fastapi import APIRouter, status

from app.core.dependencias import sugerencia_service

router = APIRouter(prefix="/api/v1/pacientes", tags=["Rutinas"])


# HU-022: Sugerir ajuste de rutina con IA (se busca al paciente por cédula)
@router.post(
    "/{documento}/rutina/sugerencia",
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "Sugerencia generada", "content": {"application/json": {"example": {
            "mensaje": "Sugerencia generada exitosamente",
            "data": {"nombrePaciente": "Ana María Gómez", "documento": "1098765432",
                     "idAsignacion": 71, "rutina": "Fortalecimiento de rodilla nivel 1",
                     "intensidadActual": "MEDIA", "nivelesDolorAnalizados": [7, 5, 3],
                     "sugerencia": "Aumentar la intensidad de MEDIA a ALTA",
                     "justificacion": "El nivel de dolor bajó de 7 a 3 en las últimas 3 sesiones: el paciente muestra mejoría sostenida"},
            "success": True}}}},
        404: {"description": "Paciente no encontrado", "content": {"application/json": {"example": {
            "mensaje": "Paciente no encontrado", "data": None, "success": False}}}},
        422: {"description": "Sin rutina vigente u observaciones insuficientes", "content": {"application/json": {"example": {
            "mensaje": "No hay observaciones clínicas suficientes para generar una sugerencia",
            "data": None, "success": False}}}},
    },
)
def sugerir_ajuste(documento: str):
    data = sugerencia_service.sugerir_ajuste(documento)
    return {"mensaje": "Sugerencia generada exitosamente", "data": data, "success": True}