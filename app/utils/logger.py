# ============================================================
#  app/utils/logger.py
#  Historial de cambios → logs/historial.log
# ============================================================

import os
from datetime import datetime

LOG_DIR  = "logs"
LOG_FILE = os.path.join(LOG_DIR, "historial.log")

os.makedirs(LOG_DIR, exist_ok=True)


def registrar(nivel: str, mensaje: str):
    """
    Escribe una línea en el historial.
    Niveles sugeridos: INFO | INSERT | UPDATE | DELETE | TRUNCATE | BACKUP | RESTORE | ERROR
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"[{timestamp}] [{nivel.upper():^8}] {mensaje}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(linea)


def leer_historial(n: int = 100) -> list:
    """Devuelve las últimas n entradas del historial (más reciente primero)."""
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lineas = f.readlines()
    return list(reversed(lineas[-n:]))


def limpiar_historial():
    """Borra el contenido del archivo de historial."""
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("")
    registrar("INFO", "Historial limpiado manualmente")
