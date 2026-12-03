from app.domain.models import Fisioterapeuta


class FisioterapeutaRepository:
    def __init__(self):
        self._db = {
            12: Fisioterapeuta(
                idFisioterapeuta=12, nombre="Luis Gómez", documento="79123456",
                correo="luis.gomez@fisitrack.com", telefono="3101234567",
                especialidad="Rehabilitación deportiva"
            ),
            15: Fisioterapeuta(
                idFisioterapeuta=15, nombre="Paula Rincón", documento="63456789",
                correo="paula.rincon@fisitrack.com", telefono="3209876543",
                especialidad="Fisioterapia neurológica"
            ),
        }
        self._next_id = 16

    def get_by_documento_o_correo(self, documento: str, correo: str):
        for fisio in self._db.values():
            if fisio.documento == documento or fisio.correo.lower() == correo.lower():
                return fisio
        return None

    def create(self, data):
        fisio = Fisioterapeuta(idFisioterapeuta=self._next_id, **data.model_dump())
        self._db[self._next_id] = fisio
        self._next_id += 1
        return fisio