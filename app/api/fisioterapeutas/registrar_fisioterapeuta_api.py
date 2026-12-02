from fastapi import APIRouter, Header
from app.domain.models import FisioterapeutaCreate
from app.core.dependencias import fisioterapeuta_service

router = APIRouter(prefix="/api/v1/fisioterapeutas", tags=["Fisioterapeutas"])


@router.post(
    "/",
    status_code=201,
    summary="Registrar fisioterapeuta",
    responses={
        201: {"description": "Fisioterapeuta registrado exitosamente"},
        400: {"description": "Datos inválidos o incompletos"},
        403: {"description": "No tiene permisos para registrar fisioterapeutas"},
        409: {"description": "Ya existe un fisioterapeuta con ese documento o correo"},
    },
)
def registrar_fisioterapeuta(data: FisioterapeutaCreate, authorization: str | None = Header(None)):
    token = authorization.replace("Bearer ", "").strip() if authorization else None
    fisio = fisioterapeuta_service.registrar(data, token)
    return {
        "mensaje": "Fisioterapeuta registrado exitosamente",
        "data": fisio,
        "success": True
    }