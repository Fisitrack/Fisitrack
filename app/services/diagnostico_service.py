from fastapi import HTTPException, status

from app.repositories.paciente_repo import PacienteRepository
from app.repositories.tratamiento_repo import TratamientoRepository
from app.repositories.cita_previa_repo import CitaPreviaRepository


class DiagnosticoService:

    def __init__(self, paciente_repo: PacienteRepository, tratamiento_repo: TratamientoRepository,
                 cita_previa_repo: CitaPreviaRepository):
        self.paciente_repo = paciente_repo
        self.tratamiento_repo = tratamiento_repo
        self.cita_previa_repo = cita_previa_repo

    def consultar_diagnostico(self, id_paciente: int) -> dict:
        # Regla 1: el paciente debe existir
        paciente = self.paciente_repo.get_by_id(id_paciente)
        if not paciente:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="Paciente no encontrado")

        # Regla 2: debe tener un tratamiento con diagnóstico (HU-020)
        tratamiento = self.tratamiento_repo.get_by_paciente(id_paciente)
        if not tratamiento:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="El paciente no tiene un diagnóstico registrado")

        # Antecedentes: citas de fisioterapia previas (HU-028)
        antecedentes = [
            f"{c.fechaCita.isoformat()}: {c.motivo}" + (f" ({c.lugar})" if c.lugar else "")
            for c in self.cita_previa_repo.get_by_paciente(id_paciente)
        ]

        return {
            "idPaciente": id_paciente,
            "nombrePaciente": paciente.nombre,
            "diagnostico": tratamiento.diagnostico,
            "contraindicaciones": tratamiento.contraindicaciones,
            "antecedentes": antecedentes,
        }