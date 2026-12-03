from fastapi import HTTPException, status

from app.repositories.paciente_repo import PacienteRepository
from app.repositories.tratamiento_repo import TratamientoRepository
from app.repositories.asignacion_repo import AsignacionRepository
from app.repositories.rutina_repo import RutinaRepository
from app.repositories.observacion_repo import ObservacionRepository

INTENSIDADES = ["BAJA", "MEDIA", "ALTA"]


class SugerenciaService:

    def __init__(self, paciente_repo: PacienteRepository, tratamiento_repo: TratamientoRepository,
                 asignacion_repo: AsignacionRepository, rutina_repo: RutinaRepository,
                 observacion_repo: ObservacionRepository):
        self.paciente_repo = paciente_repo
        self.tratamiento_repo = tratamiento_repo
        self.asignacion_repo = asignacion_repo
        self.rutina_repo = rutina_repo
        self.observacion_repo = observacion_repo

    def sugerir_ajuste(self, documento: str) -> dict:
        # Regla 1: el paciente debe existir (se busca por cédula)
        paciente = self.paciente_repo.get_by_documento(documento)
        if not paciente:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                detail="Paciente no encontrado")
        id_paciente = paciente.idPaciente

        # Regla 2: debe tener una rutina vigente (HU-020)
        tratamiento = self.tratamiento_repo.get_by_paciente(id_paciente)
        asignacion = (self.asignacion_repo.get_vigente_por_tratamiento(tratamiento.idTratamiento)
                      if tratamiento else None)
        if not asignacion:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                                detail="El paciente no tiene una rutina vigente")

        # Regla 3: al menos 3 observaciones clínicas (HU-025)
        observaciones = self.observacion_repo.get_by_paciente(id_paciente)
        if len(observaciones) < 3:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                                detail="No hay observaciones clínicas suficientes para generar una sugerencia")

        # Módulo de IA: analiza la tendencia del dolor en las últimas 3 sesiones
        dolores = [o.datos_sesion.nivel_dolor for o in observaciones[-3:]]
        inicio, fin = dolores[0], dolores[-1]
        actual = asignacion.intensidad
        pos = INTENSIDADES.index(actual)

        if inicio - fin >= 2 and pos < 2:
            nueva = INTENSIDADES[pos + 1]
            sugerencia = f"Aumentar la intensidad de {actual} a {nueva}"
            justificacion = f"El nivel de dolor bajó de {inicio} a {fin} en las últimas 3 sesiones: el paciente muestra mejoría sostenida"
        elif fin - inicio >= 2 and pos > 0:
            nueva = INTENSIDADES[pos - 1]
            sugerencia = f"Disminuir la intensidad de {actual} a {nueva}"
            justificacion = f"El nivel de dolor subió de {inicio} a {fin} en las últimas 3 sesiones: conviene reducir la carga"
        else:
            sugerencia = f"Mantener la intensidad {actual}"
            justificacion = f"El nivel de dolor se mantiene estable ({inicio} a {fin}) en las últimas 3 sesiones"

        rutina = self.rutina_repo.get_by_id(asignacion.idRutina)
        return {
            "nombrePaciente": paciente.nombre,
            "documento": paciente.documento,
            "idAsignacion": asignacion.idAsignacion,
            "rutina": rutina.nombre if rutina else None,
            "intensidadActual": actual,
            "nivelesDolorAnalizados": dolores,
            "sugerencia": sugerencia,
            "justificacion": justificacion,
        }