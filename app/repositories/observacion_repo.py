from datetime import date
from app.domain.models import ObservacionClinica, ObservacionClinicaCreate


class ObservacionRepository:
    """Observaciones clínicas de los pacientes por sesión (en memoria)."""

    def __init__(self):
        self._db: dict[int, ObservacionClinica] = {}
        self._next_id: int = 301

    def get_by_paciente(self, id_paciente: int) -> list[ObservacionClinica]:
        # Devuelve las observaciones de un paciente (las usará la HU-022)
        return [o for o in self._db.values() if o.idPaciente == id_paciente]

    def create(self, data: ObservacionClinicaCreate) -> ObservacionClinica:
        observacion = ObservacionClinica(idObservacion=self._next_id, fecha=date.today(),
                                         **data.model_dump())
        self._db[self._next_id] = observacion
        self._next_id += 1
        return observacion