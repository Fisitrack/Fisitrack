from typing import Optional
from app.domain.models import Sesion, SesionCreate


class SesionRepository:
    """Sesiones registradas (en memoria)."""

    def __init__(self):
        self._db: dict[int, Sesion] = {}
        self._next_id: int = 201

    def get_by_cita(self, id_cita: int) -> Optional[Sesion]:
        # Busca si la cita ya tiene una sesión registrada
        for s in self._db.values():
            if s.idCita == id_cita:
                return s
        return None

    def create(self, data: SesionCreate) -> Sesion:
        sesion = Sesion(idSesion=self._next_id, **data.model_dump())
        self._db[self._next_id] = sesion
        self._next_id += 1
        return sesion