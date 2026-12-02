from datetime import date
from fastapi import HTTPException, status

from app.domain.models import CitaPrevia, CitaPreviaCreate
from app.repositories.cita_previa_repo import CitaPreviaRepository
from app.repositories.paciente_repo import PacienteRepository


class CitaPreviaService:

    def __init__(self, cita_previa_repo: CitaPreviaRepository, paciente_repo: PacienteRepository):
        self.cita_previa_repo = cita_previa_repo
        self.paciente_repo = paciente_repo

    def registrar_cita_previa(self, id_paciente: int, data: CitaPreviaCreate) -> CitaPrevia:
        # Regla 1: fecha y motivo obligatorios
        if not data.fechaCita or not data.motivo or not data.motivo.strip():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="La fecha y el motivo son obligatorios")

        # Regla 2: la fecha no puede ser futura
        if data.fechaCita > date.today():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="La fecha de la cita previa no puede ser futura")

        # Regla 3: el paciente debe existir
        paciente = self.paciente_repo.get_by_id(id_paciente)
        if not paciente:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="Paciente no encontrado")

        # Regla 4: el paciente debe estar activo
        if paciente.estado != "activo":
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                                detail="El paciente no está activo")

        return self.cita_previa_repo.create(id_paciente, data)