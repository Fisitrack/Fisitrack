from fastapi import HTTPException


class EstadoPacienteService:
    def __init__(self, paciente_repo):
        self.paciente_repo = paciente_repo

    def consultar_estado(self, id_paciente: int):
        paciente = self.paciente_repo.get_by_id(id_paciente)
        if not paciente:
            raise HTTPException(status_code=404, detail="Paciente no encontrado")

        # Solo se devuelve el id y el estado, sin datos personales
        return {
            "idPaciente": paciente.idPaciente,
            "estado": paciente.estado
        }
