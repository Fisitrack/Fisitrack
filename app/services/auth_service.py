import secrets
from datetime import datetime, timedelta
from fastapi import HTTPException, status

from app.domain.models import LoginRequest
from app.repositories.usuario_repo import UsuarioRepository, cifrar

EXPIRA_EN = 3600  # segundos (1 hora)


class AuthService:

    def __init__(self, usuario_repo: UsuarioRepository):
        self.usuario_repo = usuario_repo
        self._tokens: dict[str, dict] = {}  # token -> datos de la sesión

    def login(self, data: LoginRequest) -> dict:
        # Regla 1: usuario y contraseña obligatorios
        faltantes = [c for c in ("usuario", "contrasena") if not getattr(data, c).strip()]
        if faltantes:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="Faltan campos obligatorios: " + ", ".join(faltantes))

        # Regla 2: credenciales válidas (mismo mensaje si falla el usuario o la contraseña)
        usuario = self.usuario_repo.get_by_usuario(data.usuario)
        if not usuario or usuario.contrasena_cifrada != cifrar(data.contrasena):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                                detail="Usuario o contraseña incorrectos")

        # Regla 3: la cuenta debe estar activa
        if not usuario.activo:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                                detail="La cuenta no está activa")

        # Genera el token de acceso
        token = secrets.token_urlsafe(32)
        self._tokens[token] = {"usuario": usuario.usuario, "rol": usuario.rol,
                               "expira": datetime.now() + timedelta(seconds=EXPIRA_EN)}
        return {"token": token, "nombre": usuario.nombre, "rol": usuario.rol,
                "expira_en": EXPIRA_EN}

    # HU-085: obtiene el rol del usuario a partir de su token
    def rol_por_token(self, token: str):
        sesion = self._tokens.get(token)
        if not sesion or sesion["expira"] < datetime.now():
            return None
        return sesion["rol"]