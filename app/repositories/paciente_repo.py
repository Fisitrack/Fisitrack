from typing import Optional, List
from datetime import date
from app.domain.models import Paciente, PacienteCreate


class PacienteRepository:
    """Simulamos una base de datos con un diccionario."""

    def __init__(self):
        # Datos de prueba (HU-033): pacientes con estado inactivo y dado de alta
        self._db: dict[int, Paciente] = {
            98: Paciente(
                idPaciente=98, nombre="Pedro Castillo", documento="1045678912",
                telefono="3012345678", correo="pedro.castillo@gmail.com",
                fechaNacimiento=date(1980, 6, 12), regimen="CONTRIBUTIVO",
                estado="inactivo"
            ),
            99: Paciente(
                idPaciente=99, nombre="Sofía Ramírez", documento="1056789123",
                telefono="3023456789", correo="sofia.ramirez@gmail.com",
                fechaNacimiento=date(1975, 9, 30), regimen="SUBSIDIADO",
                estado="dado de alta"
            ),
        }
        self._next_id: int = 101

    def get_all(self) -> List[Paciente]:
        return list(self._db.values())

    def get_by_id(self, id_paciente: int) -> Optional[Paciente]:
        return self._db.get(id_paciente)

    def get_by_documento(self, documento: str) -> Optional[Paciente]:
        # Busca si ya existe un paciente con ese documento
        for paciente in self._db.values():
            if paciente.documento == documento:
                return paciente
        return None

    def create(self, data: PacienteCreate) -> Paciente:
        paciente = Paciente(
            idPaciente=self._next_id,
            estado="activo",
            **data.model_dump()
        )
        self._db[self._next_id] = paciente
        self._next_id += 1
        return paciente