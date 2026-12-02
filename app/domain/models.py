from pydantic import BaseModel, Field
from datetime import date, datetime, time


# ── HU-001: Pacientes ──
class PacienteBase(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    documento: str = Field(..., pattern=r"^\d{6,10}$")
    telefono: str = Field(..., pattern=r"^\d{10}$")
    correo: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    fechaNacimiento: date
    regimen: str | None = Field(None, pattern="^(SUBSIDIADO|CONTRIBUTIVO|ESPECIAL)$")


class PacienteCreate(PacienteBase):
    pass


class Paciente(PacienteBase):
    idPaciente: int
    estado: str = "activo"

    class Config:
        from_attributes = True


# ── HU-009: Citas ──
class CitaCreate(BaseModel):
    idPaciente: int
    idFisioterapeuta: int
    fechaHora: datetime


class Cita(CitaCreate):
    idCita: int
    estado: str = "agendada"
    motivo: str | None = None


# ── HU-011: Reprogramar cita ──
class CitaReprogramar(BaseModel):
    fechaHora: datetime


# ── HU-012: Cancelar cita ──
class CitaCancelar(BaseModel):
    motivo: str | None = None


# ── HU-013: Registrar horario disponible ──
class BloqueHorario(BaseModel):
    fecha: date
    hora_inicio: time
    hora_fin: time


class HorarioCreate(BaseModel):
    idFisioterapeuta: int
    bloques: list[BloqueHorario]


# ── HU-016: Registrar rutina en el catálogo ──
class Ejercicio(BaseModel):
    nombre: str
    series: int
    repeticiones: int


class RutinaCreate(BaseModel):
    nombre: str
    ejercicios: list[Ejercicio]
    duracion_minutos: int
    tipo: str


class Rutina(RutinaCreate):
    idRutina: int


# ── HU-020: Asignar rutina a un tratamiento ──
class Tratamiento(BaseModel):
    idTratamiento: int
    idPaciente: int
    diagnostico: str
    contraindicaciones: list[str]


class AsignacionCreate(BaseModel):
    idRutina: int
    intensidad: str
    restricciones: str | None = None


class Asignacion(AsignacionCreate):
    idAsignacion: int
    idTratamiento: int
    estado: str = "vigente"


# ── HU-023: Registrar sesión y asistencia ──
class SesionCreate(BaseModel):
    idCita: int
    asistencia: bool
    notas: str | None = None
    motivo: str | None = None


class Sesion(SesionCreate):
    idSesion: int


# ── HU-028: Registrar citas de fisioterapia previas ──
class CitaPreviaCreate(BaseModel):
    fechaCita: date | None = None
    motivo: str | None = None
    lugar: str | None = None
    observaciones: str | None = None


class CitaPrevia(CitaPreviaCreate):
    idCitaPrevia: int
    idPaciente: int
    fechaRegistro: date


# ── HU-025: Registrar observaciones clínicas del paciente en cada sesión ──
class DatosSesion(BaseModel):
    nivel_dolor: int
    movilidad: str | None = None
    descripcion: str | None = None


class ObservacionClinicaCreate(BaseModel):
    idPaciente: int
    datos_sesion: DatosSesion
    observaciones: str | None = None


class ObservacionClinica(ObservacionClinicaCreate):
    idObservacion: int
    fecha: date


# ── HU-081: Iniciar sesión ──
class LoginRequest(BaseModel):
    usuario: str
    contrasena: str


class Usuario(BaseModel):
    usuario: str
    nombre: str
    rol: str
    contrasena_cifrada: str
    activo: bool = True



# ── HU-085: Registrar perfil profesional del fisioterapeuta ──
class FisioterapeutaCreate(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=100)
    documento: str = Field(..., pattern=r"^\d{6,10}$")
    correo: str = Field(..., pattern=r"^[\w\.-]+@[\w\.-]+\.\w+$")
    telefono: str = Field(..., pattern=r"^\d{10}$")
    especialidad: str = Field(..., min_length=3)


class Fisioterapeuta(FisioterapeutaCreate):
    idFisioterapeuta: int
    estado: str = "activo"