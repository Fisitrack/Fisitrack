import json
from pathlib import Path
from fastapi import HTTPException

RUTA_CONFIG = Path(__file__).resolve().parents[2] / "config" / "copago.json"


class CopagoService:
    def __init__(self, cita_repo, paciente_repo):
        self.cita_repo = cita_repo
        self.paciente_repo = paciente_repo

    def _valores_configurados(self):
        with open(RUTA_CONFIG, encoding="utf-8") as archivo:
            return json.load(archivo)

    def calcular_copago(self, documento: str):
        if not documento.isdigit() or not 6 <= len(documento) <= 10:
            raise HTTPException(status_code=400, detail="La cédula debe tener entre 6 y 10 dígitos")

        paciente = self.paciente_repo.get_by_documento(documento)
        if not paciente:
            raise HTTPException(status_code=404, detail="Paciente no encontrado")

        citas = [c for c in self.cita_repo.get_all() if c.idPaciente == paciente.idPaciente]
        if not citas:
            raise HTTPException(status_code=404, detail="El paciente no tiene citas registradas")

        agendadas = [c for c in citas if c.estado == "agendada"]
        if not agendadas:
            raise HTTPException(status_code=422, detail="No se calcula copago de una cita cancelada")

        if not paciente.regimen:
            raise HTTPException(status_code=422, detail="El paciente no tiene un régimen registrado")

        valor = self._valores_configurados().get(paciente.regimen)
        if valor is None:
            raise HTTPException(status_code=422, detail="No hay un valor de copago configurado para el régimen del paciente")

        return {
            "nombrePaciente": paciente.nombre,
            "documento": paciente.documento,
            "regimen": paciente.regimen,
            "valor_copago": valor,
            "citas": [
                {"idCita": c.idCita, "fechaHora": c.fechaHora, "idFisioterapeuta": c.idFisioterapeuta}
                for c in agendadas
            ]
        }