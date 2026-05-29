# ============================================================
#  app/config.py
#  Configuración central — cambia aquí para Biblioteca o Gimnasio
# ============================================================

# ── Base de datos ────────────────────────────────────────────
DB_CONFIG = {
    "user":              "root",
    "password":          "",          # vacío en XAMPP por defecto
    "host":              "localhost",
    "port":              3306,
    "database":          "biblioteca", # ← cambia a "gimnasio" para la otra versión
    "raise_on_warnings": True,
}

# ── Pool de conexiones ───────────────────────────────────────
POOL_NAME = "app_pool"
POOL_SIZE  = 5          # conexiones simultáneas

# ── Flask ────────────────────────────────────────────────────
SECRET_KEY = "proyecto_db_2024_secreto"
