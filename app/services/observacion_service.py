from fastapi import HTTPException, status

from app.domain.models import ObservacionClinica, ObservacionClinicaCreate
from app.repositories.observacion_repo import ObservacionRepository
from app.repositories.paciente_repo import PacienteRepository
from app.repositories.tratamiento_repo import TratamientoRepository


class ObservacionService:

    def __init__(self, observacion_repo: ObservacionRepository,
                 paciente_repo: PacienteRepository, tratamiento_repo: TratamientoRepository):
        self.observacion_repo = observacion_repo
        self.paciente_repo = paciente_repo
        self.tratamiento_repo = tratamiento_repo

    def registrar_observacion(self, data: ObservacionClinicaCreate) -> ObservacionClinica:
        # Regla 1: nivel de dolor entre 0 y 10
        if not 0 <= data.datos_sesion.nivel_dolor <= 10:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                detail="El nivel de dolor debe estar entre 0 y 10")

        # Regla 2: el paciente debe existir
        if not self.paciente_repo.get_by_id(data.idPaciente):
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="Paciente no encontrado")

        # Regla 3: el paciente debe tener un tratamiento activo
        if not self.tratamiento_repo.get_by_paciente(data.idPaciente):
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                                detail="El paciente no tiene un tratamiento activo")

        return self.observacion_repo.create(data)