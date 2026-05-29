# ============================================================
#  app/database/connection.py
#  Pool de conexiones — se crea UNA vez al arrancar la app
# ============================================================

import mysql.connector.pooling as pooling
from app.config import DB_CONFIG, POOL_NAME, POOL_SIZE

_pool = None   # referencia global al pool


def inicializar_pool():
    """
    Crea el pool de conexiones al inicio.
    Llama esta función UNA sola vez desde main.py.
    """
    global _pool
    _pool = pooling.MySQLConnectionPool(
        pool_name=POOL_NAME,
        pool_size=POOL_SIZE,
        **DB_CONFIG,
    )
    print(f"✔  Pool '{POOL_NAME}' listo ({POOL_SIZE} conexiones)")


def obtener_conexion():
    """
    Obtiene una conexión libre del pool.
    SIEMPRE úsala dentro de un bloque try/finally y llama
    conexion.close() al terminar (eso la devuelve al pool).
    """
    if _pool is None:
        raise RuntimeError(
            "El pool no está inicializado. "
            "Llama a inicializar_pool() al inicio del programa."
        )
    return _pool.get_connection()
