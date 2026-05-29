# ============================================================
#  app/models/biblioteca/prestamos.py
#  CRUD completo para la tabla `prestamos`
# ============================================================

from app.database.connection import obtener_conexion
from app.utils.logger import registrar
from app.utils.validators import validar_texto, validar_fecha, validar_booleano
from app.exceptions import RegistroNoEncontrado


# ─── SELECT ───────────────────────────────────────────────────
def obtener_todos() -> list:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.*, l.titulo AS libro_titulo
            FROM   prestamos p
            JOIN   libros    l ON p.id_libro = l.id_libro
            ORDER  BY p.fecha_prestamo DESC
        """)
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()


def obtener_por_id(id_prestamo: int) -> dict:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM prestamos WHERE id_prestamo = %s", (id_prestamo,))
        fila = cursor.fetchone()
        if not fila:
            raise RegistroNoEncontrado(f"No existe ningún préstamo con ID {id_prestamo}")
        return fila
    finally:
        cursor.close()
        conexion.close()


# ─── INSERT ───────────────────────────────────────────────────
def insertar(id_libro, nombre_usuario, fecha_prestamo, fecha_devolucion=None, devuelto=False) -> int:
    nombre_usuario   = validar_texto(nombre_usuario, "Nombre de usuario", solo_letras=False)
    fecha_prestamo   = validar_fecha(fecha_prestamo,   "Fecha de préstamo")
    fecha_devolucion = validar_fecha(fecha_devolucion, "Fecha de devolución") if fecha_devolucion else None
    devuelto         = validar_booleano(devuelto)

    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO prestamos (id_libro,nombre_usuario,fecha_prestamo,fecha_devolucion,devuelto) VALUES (%s,%s,%s,%s,%s)",
            (int(id_libro), nombre_usuario, fecha_prestamo, fecha_devolucion, devuelto),
        )
        conexion.commit()
        nuevo_id = cursor.lastrowid
        registrar("INSERT", f"Préstamo ID={nuevo_id}: libro={id_libro}, usuario='{nombre_usuario}'")
        return nuevo_id
    finally:
        cursor.close()
        conexion.close()


# ─── UPDATE ───────────────────────────────────────────────────
def actualizar(id_prestamo: int, id_libro, nombre_usuario, fecha_prestamo, fecha_devolucion=None, devuelto=False):
    obtener_por_id(id_prestamo)
    nombre_usuario   = validar_texto(nombre_usuario, "Nombre de usuario", solo_letras=False)
    fecha_prestamo   = validar_fecha(fecha_prestamo,   "Fecha de préstamo")
    fecha_devolucion = validar_fecha(fecha_devolucion, "Fecha de devolución") if fecha_devolucion else None
    devuelto         = validar_booleano(devuelto)

    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE prestamos SET id_libro=%s,nombre_usuario=%s,fecha_prestamo=%s,fecha_devolucion=%s,devuelto=%s WHERE id_prestamo=%s",
            (int(id_libro), nombre_usuario, fecha_prestamo, fecha_devolucion, devuelto, id_prestamo),
        )
        conexion.commit()
        registrar("UPDATE", f"Préstamo ID={id_prestamo} actualizado")
    finally:
        cursor.close()
        conexion.close()


# ─── DELETE ───────────────────────────────────────────────────
def eliminar(id_prestamo: int):
    prestamo = obtener_por_id(id_prestamo)
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM prestamos WHERE id_prestamo = %s", (id_prestamo,))
        conexion.commit()
        registrar("DELETE", f"Préstamo ID={id_prestamo}: usuario='{prestamo['nombre_usuario']}' eliminado")
    finally:
        cursor.close()
        conexion.close()


# ─── TRUNCATE ─────────────────────────────────────────────────
def truncar():
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("TRUNCATE TABLE prestamos")
        conexion.commit()
        registrar("TRUNCATE", "Tabla 'prestamos' truncada")
    finally:
        cursor.close()
        conexion.close()
