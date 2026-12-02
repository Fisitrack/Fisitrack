from fastapi import APIRouter, status

from app.domain.models import LoginRequest
from app.core.dependencias import auth_service

router = APIRouter(prefix="/api/v1/auth", tags=["Autenticación"])


# HU-081: Iniciar sesión
@router.post(
    "/login",
    status_code=status.HTTP_200_OK,
    responses={
        200: {"description": "Inicio de sesión exitoso", "content": {"application/json": {"example": {
            "mensaje": "Inicio de sesión exitoso",
            "data": {"token": "Xy7k...", "nombre": "Luis Gómez", "rol": "FISIOTERAPEUTA",
                     "expira_en": 3600},
            "success": True}}}},
        400: {"description": "Campos faltantes", "content": {"application/json": {"example": {
            "mensaje": "Faltan campos obligatorios: contrasena", "data": None, "success": False}}}},
        401: {"description": "Credenciales inválidas", "content": {"application/json": {"example": {
            "mensaje": "Usuario o contraseña incorrectos", "data": None, "success": False}}}},
        403: {"description": "Cuenta inactiva", "content": {"application/json": {"example": {
            "mensaje": "La cuenta no está activa", "data": None, "success": False}}}},
    },
)
def iniciar_sesion(data: LoginRequest):
    sesion = auth_service.login(data)
    return {"mensaje": "Inicio de sesión exitoso", "data": sesion, "success": True}