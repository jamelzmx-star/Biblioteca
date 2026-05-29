# ============================================================
#  app/models/biblioteca/autores.py
#  CRUD completo para la tabla `autores`
# ============================================================

from app.database.connection import obtener_conexion
from app.utils.logger import registrar
from app.utils.validators import validar_texto, validar_fecha
from app.exceptions import ValidacionError, RegistroNoEncontrado


# ─── Validación interna ───────────────────────────────────────
def _validar(nombre, apellido, nacionalidad=None, fecha_nacimiento=None) -> dict:
    return {
        "nombre":           validar_texto(nombre,      "Nombre"),
        "apellido":         validar_texto(apellido,    "Apellido"),
        "nacionalidad":     validar_texto(nacionalidad, "Nacionalidad", min_len=0) if nacionalidad else None,
        "fecha_nacimiento": validar_fecha(fecha_nacimiento, "Fecha de nacimiento") if fecha_nacimiento else None,
    }


# ─── SELECT ───────────────────────────────────────────────────
def obtener_todos() -> list:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM autores ORDER BY apellido, nombre")
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()


def obtener_por_id(id_autor: int) -> dict:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM autores WHERE id_autor = %s", (id_autor,))
        fila = cursor.fetchone()
        if not fila:
            raise RegistroNoEncontrado(f"No existe ningún autor con ID {id_autor}")
        return fila
    finally:
        cursor.close()
        conexion.close()


# ─── INSERT ───────────────────────────────────────────────────
def insertar(nombre, apellido, nacionalidad=None, fecha_nacimiento=None) -> int:
    datos = _validar(nombre, apellido, nacionalidad, fecha_nacimiento)
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO autores (nombre, apellido, nacionalidad, fecha_nacimiento) VALUES (%s,%s,%s,%s)",
            (datos["nombre"], datos["apellido"], datos["nacionalidad"], datos["fecha_nacimiento"]),
        )
        conexion.commit()
        nuevo_id = cursor.lastrowid
        registrar("INSERT", f"Autor ID={nuevo_id}: {datos['nombre']} {datos['apellido']}")
        return nuevo_id
    finally:
        cursor.close()
        conexion.close()


# ─── UPDATE ───────────────────────────────────────────────────
def actualizar(id_autor: int, nombre, apellido, nacionalidad=None, fecha_nacimiento=None):
    obtener_por_id(id_autor)          # lanza RegistroNoEncontrado si no existe
    datos = _validar(nombre, apellido, nacionalidad, fecha_nacimiento)
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE autores SET nombre=%s, apellido=%s, nacionalidad=%s, fecha_nacimiento=%s WHERE id_autor=%s",
            (datos["nombre"], datos["apellido"], datos["nacionalidad"], datos["fecha_nacimiento"], id_autor),
        )
        conexion.commit()
        registrar("UPDATE", f"Autor ID={id_autor} actualizado")
    finally:
        cursor.close()
        conexion.close()


# ─── DELETE ───────────────────────────────────────────────────
def eliminar(id_autor: int):
    autor = obtener_por_id(id_autor)
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM autores WHERE id_autor = %s", (id_autor,))
        conexion.commit()
        registrar("DELETE", f"Autor ID={id_autor}: {autor['nombre']} {autor['apellido']} eliminado")
    finally:
        cursor.close()
        conexion.close()


# ─── TRUNCATE ─────────────────────────────────────────────────
def truncar():
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        cursor.execute("TRUNCATE TABLE autores")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        conexion.commit()
        registrar("TRUNCATE", "Tabla 'autores' truncada")
    finally:
        cursor.close()
        conexion.close()
