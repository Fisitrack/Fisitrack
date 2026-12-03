from app.repositories.paciente_repo import PacienteRepository
from app.services.paciente_service import PacienteService
from app.repositories.cita_repo import CitaRepository
from app.services.cita_service import CitaService

# Una sola instancia para que todos los endpoints compartan los datos
repo = PacienteRepository()
paciente_service = PacienteService(repo)

cita_repo = CitaRepository()
cita_service = CitaService(cita_repo, repo)


from app.repositories.horario_repo import HorarioRepository
from app.services.horario_service import HorarioService

horario_repo = HorarioRepository()
horario_service = HorarioService(horario_repo)


from app.repositories.rutina_repo import RutinaRepository
from app.services.rutina_service import RutinaService

rutina_repo = RutinaRepository()
rutina_service = RutinaService(rutina_repo)


from app.repositories.tratamiento_repo import TratamientoRepository
from app.repositories.asignacion_repo import AsignacionRepository
from app.services.asignacion_service import AsignacionService

tratamiento_repo = TratamientoRepository()
asignacion_repo = AsignacionRepository()
asignacion_service = AsignacionService(asignacion_repo, rutina_repo, tratamiento_repo)

from app.repositories.sesion_repo import SesionRepository
from app.services.sesion_service import SesionService

sesion_repo = SesionRepository()
sesion_service = SesionService(sesion_repo, cita_repo)


from app.repositories.cita_previa_repo import CitaPreviaRepository
from app.services.cita_previa_service import CitaPreviaService

cita_previa_repo = CitaPreviaRepository()
cita_previa_service = CitaPreviaService(cita_previa_repo, repo)

from app.repositories.observacion_repo import ObservacionRepository
from app.services.observacion_service import ObservacionService

observacion_repo = ObservacionRepository()
observacion_service = ObservacionService(observacion_repo, repo, tratamiento_repo)


from app.services.sugerencia_service import SugerenciaService

sugerencia_service = SugerenciaService(repo, tratamiento_repo, asignacion_repo,
                                       rutina_repo, observacion_repo)



from app.services.diagnostico_service import DiagnosticoService

diagnostico_service = DiagnosticoService(repo, tratamiento_repo, cita_previa_repo)


from app.repositories.usuario_repo import UsuarioRepository
from app.services.auth_service import AuthService

usuario_repo = UsuarioRepository()
auth_service = AuthService(usuario_repo)

from app.services.copago_service import CopagoService
copago_service = CopagoService(cita_repo, repo)

from app.repositories.fisioterapeuta_repo import FisioterapeutaRepository
from app.services.fisioterapeuta_service import FisioterapeutaService
fisioterapeuta_repo = FisioterapeutaRepository()
fisioterapeuta_service = FisioterapeutaService(fisioterapeuta_repo, auth_service)
from app.services.estado_paciente_service import EstadoPacienteService
estado_paciente_service = EstadoPacienteService(repo)
