import hashlib
from typing import Optional
from app.domain.models import Usuario


def cifrar(contrasena: str) -> str:
    # Cifra la contraseña con SHA-256 (nunca se guarda en texto plano)
    return hashlib.sha256(contrasena.encode()).hexdigest()


class UsuarioRepository:
    """Usuarios de prueba en memoria (hasta conectar la base de datos)."""

    def __init__(self):
        self._db: dict[str, Usuario] = {
            "recepcion1": Usuario(usuario="recepcion1", nombre="Sofía Ramírez",
                                  rol="RECEPCIONISTA", contrasena_cifrada=cifrar("Recep2026*")),
            "lgomez": Usuario(usuario="lgomez", nombre="Luis Gómez",
                              rol="FISIOTERAPEUTA", contrasena_cifrada=cifrar("Fisio2026*")),
            "admin": Usuario(usuario="admin", nombre="Marta Rojas",
                             rol="ADMINISTRADOR", contrasena_cifrada=cifrar("Admin2026*")),
            "pinactivo": Usuario(usuario="pinactivo", nombre="Pedro Díaz",
                                 rol="FISIOTERAPEUTA", contrasena_cifrada=cifrar("Fisio2026*"),
                                 activo=False),
        }

    def get_by_usuario(self, usuario: str) -> Optional[Usuario]:
        return self._db.get(usuario)