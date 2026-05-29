# ============================================================
#  app/utils/backup.py
#  Respaldo y restauración de la base de datos en archivos JSON
# ============================================================

import json
import os
from datetime import datetime, date
from decimal import Decimal
from app.database.connection import obtener_conexion
from app.utils.logger import registrar

BACKUP_DIR = "backups"
# ── IMPORTANTE: ajusta esta lista si cambias de base de datos ──
TABLAS = ["autores", "libros", "prestamos"]   # ← Biblioteca
# TABLAS = ["entrenadores", "miembros", "membresias"]  # ← Gimnasio

os.makedirs(BACKUP_DIR, exist_ok=True)


# ─── Serializador personalizado ───────────────────────────────
class _SerializadorJSON(json.JSONEncoder):
    """Convierte tipos especiales de MySQL a JSON."""
    def default(self, obj):
        if isinstance(obj, (date, datetime)):
            return obj.isoformat()
        if isinstance(obj, Decimal):
            return float(obj)
        return super().default(obj)


# ─── Generar respaldo ─────────────────────────────────────────
def generar_respaldo() -> str:
    """
    Lee todas las tablas y las guarda en un archivo JSON.
    Devuelve la ruta del archivo creado.
    """
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)

        respaldo = {
            "_meta": {
                "fecha":   datetime.now().isoformat(),
                "tablas":  TABLAS,
                "version": "1.0",
            }
        }

        for tabla in TABLAS:
            cursor.execute(f"SELECT * FROM `{tabla}`")
            respaldo[tabla] = cursor.fetchall()

        timestamp    = datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_arch  = os.path.join(BACKUP_DIR, f"backup_{timestamp}.json")

        with open(nombre_arch, "w", encoding="utf-8") as f:
            json.dump(respaldo, f, cls=_SerializadorJSON, ensure_ascii=False, indent=2)

        registrar("BACKUP", f"Respaldo generado: {nombre_arch}")
        return nombre_arch

    finally:
        cursor.close()
        conexion.close()


# ─── Listar respaldos ─────────────────────────────────────────
def listar_respaldos() -> list:
    """Devuelve la lista de archivos .json en la carpeta backups (más reciente primero)."""
    archivos = [
        os.path.join(BACKUP_DIR, f)
        for f in os.listdir(BACKUP_DIR)
        if f.endswith(".json")
    ]
    return sorted(archivos, reverse=True)


# ─── Restaurar respaldo ───────────────────────────────────────
def restaurar_respaldo(archivo: str):
    """
    Trunca todas las tablas y las repuebla desde el archivo JSON.
    ⚠️  Esta acción BORRA los datos actuales.
    """
    if not os.path.exists(archivo):
        raise FileNotFoundError(f"No se encontró el archivo: {archivo}")

    with open(archivo, "r", encoding="utf-8") as f:
        datos = json.load(f)

    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()

        # Desactivar verificación de FK para poder truncar en cualquier orden
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

        for tabla in reversed(TABLAS):          # reversed respeta dependencias al vaciar
            cursor.execute(f"TRUNCATE TABLE `{tabla}`")

        for tabla in TABLAS:
            if tabla not in datos or not datos[tabla]:
                continue
            columnas     = list(datos[tabla][0].keys())
            placeholders = ", ".join(["%s"] * len(columnas))
            cols_str     = ", ".join(f"`{c}`" for c in columnas)
            query        = f"INSERT INTO `{tabla}` ({cols_str}) VALUES ({placeholders})"
            for fila in datos[tabla]:
                cursor.execute(query, list(fila.values()))

        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        conexion.commit()
        registrar("RESTORE", f"Base de datos restaurada desde: {archivo}")

    except Exception as e:
        conexion.rollback()
        registrar("ERROR", f"Error al restaurar: {e}")
        raise
    finally:
        cursor.close()
        conexion.close()
