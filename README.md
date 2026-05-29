# Sistema de Gestión — Biblioteca / Gimnasio
Proyecto Python con MySQL, Pool de conexiones, CRUD, historial .log, respaldos .json y doble interfaz (consola + web Flask).

---

## Estructura del proyecto

```
proyecto_db/
├── main.py                         ← Punto de entrada
├── requirements.txt
├── sql/
│   ├── biblioteca.sql              ← Script DB Opción A ✅
│   └── gimnasio.sql                ← Script DB Opción B
├── logs/
│   └── historial.log               ← Se genera automáticamente
├── backups/
│   └── backup_YYYYMMDD_HHMMSS.json ← Se genera al hacer respaldo
└── app/
    ├── config.py                   ← Configuración central (DB, pool, Flask)
    ├── exceptions.py               ← Excepciones personalizadas
    ├── database/
    │   └── connection.py           ← Pool de conexiones MySQLConnectionPool
    ├── utils/
    │   ├── logger.py               ← Historial de cambios (.log)
    │   ├── validators.py           ← Validaciones reutilizables
    │   └── backup.py               ← Respaldo y restauración (.json)
    ├── models/
    │   ├── biblioteca/             ← Opción A (activa por defecto)
    │   │   ├── autores.py
    │   │   ├── libros.py
    │   │   └── prestamos.py
    │   └── gimnasio/               ← Opción B (ver "Cambiar de versión")
    │       ├── entrenadores.py
    │       ├── miembros.py
    │       └── membresias.py
    ├── console/
    │   └── menu.py                 ← Menú interactivo de terminal
    └── web/
        ├── app_flask.py            ← Flask app factory
        ├── routes.py               ← Todas las rutas HTTP
        └── templates/              ← HTML con Jinja2 + Bootstrap 5
            ├── base.html
            ├── index.html
            ├── historial.html
            ├── respaldos.html
            ├── autores/
            ├── libros/
            └── prestamos/
```

---

## Requisitos previos

- **Python 3.10+** instalado
- **XAMPP** con MySQL corriendo (Apache NO es necesario)

---

## Pasos de instalación

### 1. Crear la base de datos en XAMPP

1. Abre XAMPP → inicia el servicio **MySQL**
2. Abre tu navegador → ve a `http://localhost/phpmyadmin`
3. Haz clic en **SQL** (pestaña superior)
4. Pega el contenido de `sql/biblioteca.sql` y ejecuta
5. Verifica que la base de datos **biblioteca** se haya creado con sus 3 tablas

### 2. Crear el entorno virtual (venv)

```bash
#En vscode 
Ctrl + Shift + P 

# Desde la carpeta del proyecto
python -m venv venv

# Activar en Windows
venv\Scripts\activate

# Activar en Mac/Linux
source venv/bin/activate
```

Sabrás que está activo porque aparece `(venv)` al inicio de tu terminal.

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Verificar la configuración

Abre `app/config.py` y confirma:
```python
DB_CONFIG = {
    "user":     "root",
    "password": "",          # vacío en XAMPP por defecto
    "host":     "localhost",
    "port":     3306,
    "database": "biblioteca",
}
```

### 5. Ejecutar el programa

```bash
python main.py
```

Verás un menú para elegir entre **consola** o **web**.

---

## Uso de la interfaz web

1. Selecciona la opción **2** al iniciar
2. Abre tu navegador en `http://localhost:5000`
3. Navega con el menú lateral izquierdo

---

## Cambiar a la versión Gimnasio (Opción B)

1. Crea la base de datos ejecutando `sql/gimnasio.sql` en phpMyAdmin
2. En `app/config.py` cambia `"database": "biblioteca"` → `"database": "gimnasio"`
3. En `app/utils/backup.py` cambia `TABLAS`:
   ```python
   TABLAS = ["entrenadores", "miembros", "membresias"]
   ```
4. En `app/console/menu.py` cambia los imports de `biblioteca` → `gimnasio`
5. En `app/web/routes.py` cambia los imports de `biblioteca` → `gimnasio`

---

## Funcionalidades implementadas

| Requisito                      | Dónde                              |
|-------------------------------|-------------------------------------|
| Conexión a base de datos      | `app/database/connection.py`        |
| Pool de conexiones            | `MySQLConnectionPool` (tamaño 5)    |
| Funciones CRUD                | `app/models/biblioteca/*.py`        |
| Mínimo 3 tablas               | autores, libros, prestamos          |
| Menú de funciones             | consola: `menu.py` / web: Flask     |
| Validación de información     | `app/utils/validators.py`           |
| Opción de truncar tablas      | en CRUD + consola + web             |
| Historial de cambios (.log)   | `app/utils/logger.py` → `logs/`     |
| Apartado para revisar historial| consola: opción 4 / web: /historial |
| Respaldo en archivos .json    | `app/utils/backup.py` → `backups/`  |
| Restauración desde .json      | `restaurar_respaldo()` en backup.py |

---

## Comandos útiles

```bash
# Activar venv (Windows)
venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar
python main.py

# Desactivar venv
deactivate
```
