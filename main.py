from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.auth.iniciar_sesion_api import router as iniciar_sesion_router
from app.api.fisioterapeutas.registrar_fisioterapeuta_api import router as registrar_fisioterapeuta_router
from app.api.pacientes.registrar_paciente_api import router as registrar_paciente_router
from app.api.pacientes.consultar_paciente_api import router as consultar_paciente_router
from app.api.pacientes.registrar_citas_previas_api import router as registrar_citas_previas_router
from app.api.citas.crear_cita_api import router as crear_cita_router
from app.api.citas.consultar_citas_api import router as consultar_cita_router
from app.api.citas.reprogramar_cita_api import router as reprogramar_cita_router
from app.api.citas.cancelar_cita_api import router as cancelar_cita_router
from app.api.citas.estadistica_citas_mes_api import router as estadistica_citas_mes_router
from app.api.citas.calcular_copago_api import router as calcular_copago_router
from app.api.horarios.registrar_horario_api import router as registrar_horario_router
from app.api.rutinas.registrar_rutina_api import router as registrar_rutina_router
from app.api.rutinas.sugerir_ajuste_api import router as sugerir_ajuste_router
from app.api.tratamientos.asignar_rutina_api import router as asignar_rutina_router
from app.api.sesiones.registrar_sesion_api import router as registrar_sesion_router
from app.api.observaciones.registrar_observacion_api import router as registrar_observacion_router
from app.api.internas.consultar_diagnostico_api import router as consultar_diagnostico_router
from app.api.internas.consultar_estado_paciente_api import router as consultar_estado_paciente_router


app = FastAPI(
    title="Fisitrack",
    description="API REST de FisiTrack con arquitectura de capas",
    version="1.0.0"
)

# ── Registro de endpoints (en el orden en que se muestran en Swagger) ──
app.include_router(iniciar_sesion_router)
app.include_router(registrar_fisioterapeuta_router)
app.include_router(registrar_paciente_router)
app.include_router(consultar_paciente_router)
app.include_router(registrar_citas_previas_router)
app.include_router(crear_cita_router)
app.include_router(consultar_cita_router)
app.include_router(reprogramar_cita_router)
app.include_router(cancelar_cita_router)
app.include_router(estadistica_citas_mes_router)
app.include_router(calcular_copago_router)
app.include_router(registrar_horario_router)
app.include_router(registrar_rutina_router)
app.include_router(asignar_rutina_router)
app.include_router(registrar_sesion_router)
app.include_router(registrar_observacion_router)
app.include_router(sugerir_ajuste_router)
app.include_router(consultar_diagnostico_router)
app.include_router(consultar_estado_paciente_router)



@app.get("/health")
def health():
    return {"status": "ok", "version": "1.0.0", "environment": "development"}


# ── Datos incompletos o con formato inválido -> 400 ──
@app.exception_handler(RequestValidationError)
def error_validacion(request: Request, exc: RequestValidationError):
    ruta = request.url.path
    errores = exc.errors()
    faltantes = [str(e["loc"][-1]) for e in errores if e["type"] == "missing"]
    campos = [str(e["loc"][-1]) for e in errores]

    if ruta.startswith("/api/v1/interno"):
        mensaje = "El id del paciente no es válido"

    elif ruta.startswith("/api/v1/fisioterapeutas"):
        if faltantes:
            mensaje = "Faltan campos obligatorios: " + ", ".join(faltantes)
        elif "correo" in campos:
            mensaje = "Correo inválido. Use el formato usuario@dominio.com"
        elif "telefono" in campos:
            mensaje = "Teléfono inválido. Debe tener 10 dígitos numéricos"
        elif "documento" in campos:
            mensaje = "Documento inválido. Debe tener entre 6 y 10 dígitos"
        else:
            mensaje = "Datos inválidos o incompletos"

    elif ruta.startswith("/api/v1/citas"):
        mensaje = "Fecha y hora no válidas. Use formato AAAA-MM-DDTHH:MM:SS y una fecha futura"

    elif ruta.startswith("/api/v1/horarios"):
        mensaje = "Formato inválido. Use fecha AAAA-MM-DD y hora HH:MM"

    elif ruta.startswith(("/api/v1/rutinas", "/api/v1/observaciones-clinicas", "/api/v1/auth")):
        if faltantes:
            mensaje = "Faltan campos obligatorios: " + ", ".join(faltantes)
        elif "duracion_minutos" in campos:
            mensaje = "La duración debe ser un número entero mayor a cero"
        else:
            mensaje = "Datos inválidos o incompletos"

    else:
        mensaje = "Datos incompletos o con formato inválido"

    return JSONResponse(
        status_code=400,
        content={"mensaje": mensaje, "data": None, "success": False}
    )


# ── Otros errores (404, 403, 409, 422...) con el mismo formato ──
@app.exception_handler(HTTPException)
def error_http(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"mensaje": exc.detail, "data": None, "success": False}
    )