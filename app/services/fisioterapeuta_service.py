from fastapi import HTTPException


class FisioterapeutaService:
    def __init__(self, fisioterapeuta_repo, auth_service):
        self.repo = fisioterapeuta_repo
        self.auth_service = auth_service

    def registrar(self, data, token: str | None):
        # Solo el administrador puede registrar fisioterapeutas
        rol = self.auth_service.rol_por_token(token) if token else None
        if not rol or rol.upper() != "ADMINISTRADOR":
            raise HTTPException(status_code=403, detail="No tiene permisos para registrar fisioterapeutas")

        # No se permite documento ni correo repetido
        if self.repo.get_by_documento_o_correo(data.documento, data.correo):
            raise HTTPException(status_code=409, detail="Ya existe un fisioterapeuta con ese documento o correo")

        return self.repo.create(data)