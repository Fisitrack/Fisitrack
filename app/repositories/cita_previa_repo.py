from datetime import date
from app.domain.models import CitaPrevia, CitaPreviaCreate


class CitaPreviaRepository:
    """Citas de fisioterapia previas de los pacientes (en memoria)."""

    def __init__(self):
        self._db: dict[int, CitaPrevia] = {}
        self._next_id: int = 401

    def create(self, id_paciente: int, data: CitaPreviaCreate) -> CitaPrevia:
        cita_previa = CitaPrevia(idCitaPrevia=self._next_id, idPaciente=id_paciente,
                                 fechaRegistro=date.today(), **data.model_dump())
        self._db[self._next_id] = cita_previa
        self._next_id += 1
        return cita_previa
    
    def get_by_paciente(self, id_paciente: int) -> list[CitaPrevia]:
        # Devuelve las citas previas de un paciente (las usa la HU-036 como antecedentes)
        return [c for c in self._db.values() if c.idPaciente == id_paciente]