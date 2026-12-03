from fastapi import HTTPException, status

from app.domain.models import Sesion, SesionCreate
from app.repositories.sesion_repo import SesionRepository
from app.repositories.cita_repo import CitaRepository


class SesionService:

    def __init__(self, sesion_repo: SesionRepository, cita_repo: CitaRepository):
        self.sesion_repo = sesion_repo
        self.cita_repo = cita_repo

    def registrar_sesion(self, data: SesionCreate) -> Sesion:
        # Regla 1: si no asistió, el motivo es obligatorio
        if not data.asistencia and (not data.motivo or not data.motivo.strip()):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="El motivo de inasistencia es obligatorio")

        # Regla 2: la cita debe existir
        cita = self.cita_repo.get_by_id(data.idCita)
        if not cita:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="Cita no encontrada")

        # Regla 3: solo una sesión por cita
        if self.sesion_repo.get_by_cita(data.idCita):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                detail="La cita ya tiene una sesión registrada")

        # Regla 4: la cita no puede estar cancelada
        if cita.estado == "cancelada":
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                                detail="No se puede registrar una sesión en una cita cancelada")

        sesion = self.sesion_repo.create(data)

        # Si asistió, la cita pasa a atendida
        if data.asistencia:
            self.cita_repo.marcar_atendida(data.idCita)

        return sesion