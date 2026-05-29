# ============================================================
#  app/models/biblioteca/libros.py
#  CRUD completo para la tabla `libros`
# ============================================================

from app.database.connection import obtener_conexion
from app.utils.logger import registrar
from app.utils.validators import validar_texto, validar_decimal, validar_entero
from app.exceptions import ValidacionError, RegistroNoEncontrado


# ─── SELECT ───────────────────────────────────────────────────
def obtener_todos() -> list:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("""
            SELECT l.*,
                   CONCAT(a.nombre, ' ', a.apellido) AS autor_nombre
            FROM   libros l
            LEFT JOIN autores a ON l.id_autor = a.id_autor
            ORDER BY l.titulo
        """)
        return cursor.fetchall()
    finally:
        cursor.close()
        conexion.close()


def obtener_por_id(id_libro: int) -> dict:
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM libros WHERE id_libro = %s", (id_libro,))
        fila = cursor.fetchone()
        if not fila:
            raise RegistroNoEncontrado(f"No existe ningún libro con ID {id_libro}")
        return fila
    finally:
        cursor.close()
        conexion.close()


# ─── INSERT ───────────────────────────────────────────────────
def insertar(titulo, id_autor, genero, anio_publicacion, stock, precio) -> int:
    titulo           = validar_texto(titulo, "Título", solo_letras=False, max_len=200)
    genero           = validar_texto(genero, "Género", min_len=0, solo_letras=True) if genero else None
    anio_publicacion = validar_entero(anio_publicacion, "Año", minimo=1000) if anio_publicacion else None
    stock            = validar_entero(stock, "Stock", minimo=0)
    precio           = validar_decimal(precio, "Precio")
    id_autor         = int(id_autor) if id_autor else None

    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO libros (titulo,id_autor,genero,anio_publicacion,stock,precio) VALUES (%s,%s,%s,%s,%s,%s)",
            (titulo, id_autor, genero, anio_publicacion, stock, precio),
        )
        conexion.commit()
        nuevo_id = cursor.lastrowid
        registrar("INSERT", f"Libro ID={nuevo_id}: '{titulo}'")
        return nuevo_id
    finally:
        cursor.close()
        conexion.close()


# ─── UPDATE ───────────────────────────────────────────────────
def actualizar(id_libro: int, titulo, id_autor, genero, anio_publicacion, stock, precio):
    obtener_por_id(id_libro)
    titulo           = validar_texto(titulo, "Título", solo_letras=False, max_len=200)
    genero           = validar_texto(genero, "Género", min_len=0, solo_letras=True) if genero else None
    anio_publicacion = validar_entero(anio_publicacion, "Año", minimo=1000) if anio_publicacion else None
    stock            = validar_entero(stock, "Stock", minimo=0)
    precio           = validar_decimal(precio, "Precio")
    id_autor         = int(id_autor) if id_autor else None

    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE libros SET titulo=%s,id_autor=%s,genero=%s,anio_publicacion=%s,stock=%s,precio=%s WHERE id_libro=%s",
            (titulo, id_autor, genero, anio_publicacion, stock, precio, id_libro),
        )
        conexion.commit()
        registrar("UPDATE", f"Libro ID={id_libro}: '{titulo}' actualizado")
    finally:
        cursor.close()
        conexion.close()


# ─── DELETE ───────────────────────────────────────────────────
def eliminar(id_libro: int):
    libro = obtener_por_id(id_libro)
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM libros WHERE id_libro = %s", (id_libro,))
        conexion.commit()
        registrar("DELETE", f"Libro ID={id_libro}: '{libro['titulo']}' eliminado")
    finally:
        cursor.close()
        conexion.close()


# ─── TRUNCATE ─────────────────────────────────────────────────
def truncar():
    conexion = obtener_conexion()
    try:
        cursor = conexion.cursor()
        cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
        cursor.execute("TRUNCATE TABLE libros")
        cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
        conexion.commit()
        registrar("TRUNCATE", "Tabla 'libros' truncada")
    finally:
        cursor.close()
        conexion.close()
