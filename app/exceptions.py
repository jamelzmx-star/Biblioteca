# ============================================================
#  app/exceptions.py
#  Excepciones personalizadas del proyecto
# ============================================================


class ValidacionError(Exception):
    """Se lanza cuando un dato ingresado no pasa la validación."""
    def __init__(self, mensaje: str):
        self.mensaje = mensaje
        super().__init__(mensaje)


class RegistroNoEncontrado(Exception):
    """Se lanza cuando se busca un ID que no existe en la BD."""
    def __init__(self, mensaje: str = "Registro no encontrado"):
        self.mensaje = mensaje
        super().__init__(mensaje)
