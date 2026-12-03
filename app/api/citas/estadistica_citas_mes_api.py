from typing import Optional
from fastapi import APIRouter, Query, status

from app.core.dependencias import cita_service

router = APIRouter(prefix="/api/v1/citas", tags=["Citas"])


# HU-114: Control de citas al mes
@router.get(
    "/estadisticas/mensual",
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "Consulta exitosa", "content": {"application/json": {"example": {
            "mensaje": "Consulta de citas por mes exitosa",
            "data": {"anio": 2026, "meses": [
                {"mes": 12, "nombreMes": "Diciembre", "total": 3, "agendadas": 1,
                 "confirmadas": 0, "canceladas": 1, "atendidas": 1}],
                "total_anio": 3},
            "success": True}}}},
        400: {"description": "Año inválido", "content": {"application/json": {"example": {
            "mensaje": "Año no válido. Debe tener formato YYYY", "data": None, "success": False}}}},
    },
)
def estadistica_citas_mes(anio: Optional[str] = Query(None, description="Año en formato YYYY")):
    data = cita_service.estadistica_mensual(anio)
    return {"mensaje": "Consulta de citas por mes exitosa", "data": data, "success": True}