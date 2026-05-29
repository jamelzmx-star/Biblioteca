# ============================================================
#  app/web/routes.py
#  Rutas Flask — interfaz web del Sistema Biblioteca
# ============================================================

from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.models.biblioteca import autores, libros, prestamos
from app.utils.logger      import leer_historial, limpiar_historial
from app.utils.backup      import generar_respaldo, listar_respaldos, restaurar_respaldo
from app.exceptions        import ValidacionError, RegistroNoEncontrado

bp = Blueprint("main", __name__)


# ─── Inicio ──────────────────────────────────────────────────
@bp.route("/")
def index():
    stats = {
        "autores":   len(autores.obtener_todos()),
        "libros":    len(libros.obtener_todos()),
        "prestamos": len(prestamos.obtener_todos()),
    }
    return render_template("index.html", stats=stats)


# ════════════════════════════════════════════════════════════
#  AUTORES
# ════════════════════════════════════════════════════════════

@bp.route("/autores")
def lista_autores():
    datos = autores.obtener_todos()
    return render_template("autores/lista.html", autores=datos)


@bp.route("/autores/nuevo", methods=["GET", "POST"])
def nuevo_autor():
    if request.method == "POST":
        try:
            autores.insertar(
                request.form["nombre"],
                request.form["apellido"],
                request.form.get("nacionalidad") or None,
                request.form.get("fecha_nacimiento") or None,
            )
            flash("Autor insertado correctamente ✔", "success")
            return redirect(url_for("main.lista_autores"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("autores/form.html", autor=None, accion="Insertar")


@bp.route("/autores/editar/<int:id_autor>", methods=["GET", "POST"])
def editar_autor(id_autor):
    try:
        autor = autores.obtener_por_id(id_autor)
    except RegistroNoEncontrado as e:
        flash(str(e), "danger")
        return redirect(url_for("main.lista_autores"))

    if request.method == "POST":
        try:
            autores.actualizar(
                id_autor,
                request.form["nombre"],
                request.form["apellido"],
                request.form.get("nacionalidad") or None,
                request.form.get("fecha_nacimiento") or None,
            )
            flash("Autor actualizado correctamente ✔", "success")
            return redirect(url_for("main.lista_autores"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("autores/form.html", autor=autor, accion="Actualizar")


@bp.route("/autores/eliminar/<int:id_autor>", methods=["POST"])
def eliminar_autor(id_autor):
    try:
        autores.eliminar(id_autor)
        flash("Autor eliminado ✔", "success")
    except (RegistroNoEncontrado, Exception) as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_autores"))


@bp.route("/autores/truncar", methods=["POST"])
def truncar_autores():
    try:
        autores.truncar()
        flash("Tabla 'autores' truncada ✔", "warning")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_autores"))


# ════════════════════════════════════════════════════════════
#  LIBROS
# ════════════════════════════════════════════════════════════

@bp.route("/libros")
def lista_libros():
    datos      = libros.obtener_todos()
    lista_aut  = autores.obtener_todos()
    return render_template("libros/lista.html", libros=datos, autores=lista_aut)


@bp.route("/libros/nuevo", methods=["GET", "POST"])
def nuevo_libro():
    lista_aut = autores.obtener_todos()
    if request.method == "POST":
        try:
            libros.insertar(
                request.form["titulo"],
                request.form.get("id_autor") or None,
                request.form.get("genero") or None,
                request.form.get("anio_publicacion") or None,
                request.form["stock"],
                request.form["precio"],
            )
            flash("Libro insertado correctamente ✔", "success")
            return redirect(url_for("main.lista_libros"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("libros/form.html", libro=None, autores=lista_aut, accion="Insertar")


@bp.route("/libros/editar/<int:id_libro>", methods=["GET", "POST"])
def editar_libro(id_libro):
    try:
        libro = libros.obtener_por_id(id_libro)
    except RegistroNoEncontrado as e:
        flash(str(e), "danger")
        return redirect(url_for("main.lista_libros"))

    lista_aut = autores.obtener_todos()
    if request.method == "POST":
        try:
            libros.actualizar(
                id_libro,
                request.form["titulo"],
                request.form.get("id_autor") or None,
                request.form.get("genero") or None,
                request.form.get("anio_publicacion") or None,
                request.form["stock"],
                request.form["precio"],
            )
            flash("Libro actualizado correctamente ✔", "success")
            return redirect(url_for("main.lista_libros"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("libros/form.html", libro=libro, autores=lista_aut, accion="Actualizar")


@bp.route("/libros/eliminar/<int:id_libro>", methods=["POST"])
def eliminar_libro(id_libro):
    try:
        libros.eliminar(id_libro)
        flash("Libro eliminado ✔", "success")
    except (RegistroNoEncontrado, Exception) as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_libros"))


@bp.route("/libros/truncar", methods=["POST"])
def truncar_libros():
    try:
        libros.truncar()
        flash("Tabla 'libros' truncada ✔", "warning")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_libros"))


# ════════════════════════════════════════════════════════════
#  PRÉSTAMOS
# ════════════════════════════════════════════════════════════

@bp.route("/prestamos")
def lista_prestamos():
    datos     = prestamos.obtener_todos()
    lista_lb  = libros.obtener_todos()
    return render_template("prestamos/lista.html", prestamos=datos, libros=lista_lb)


@bp.route("/prestamos/nuevo", methods=["GET", "POST"])
def nuevo_prestamo():
    lista_lb = libros.obtener_todos()
    if request.method == "POST":
        try:
            prestamos.insertar(
                request.form["id_libro"],
                request.form["nombre_usuario"],
                request.form["fecha_prestamo"],
                request.form.get("fecha_devolucion") or None,
                request.form.get("devuelto") == "on",
            )
            flash("Préstamo registrado correctamente ✔", "success")
            return redirect(url_for("main.lista_prestamos"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("prestamos/form.html", prestamo=None, libros=lista_lb, accion="Registrar")


@bp.route("/prestamos/editar/<int:id_prestamo>", methods=["GET", "POST"])
def editar_prestamo(id_prestamo):
    try:
        prestamo = prestamos.obtener_por_id(id_prestamo)
    except RegistroNoEncontrado as e:
        flash(str(e), "danger")
        return redirect(url_for("main.lista_prestamos"))

    lista_lb = libros.obtener_todos()
    if request.method == "POST":
        try:
            prestamos.actualizar(
                id_prestamo,
                request.form["id_libro"],
                request.form["nombre_usuario"],
                request.form["fecha_prestamo"],
                request.form.get("fecha_devolucion") or None,
                request.form.get("devuelto") == "on",
            )
            flash("Préstamo actualizado correctamente ✔", "success")
            return redirect(url_for("main.lista_prestamos"))
        except (ValidacionError, Exception) as e:
            flash(f"Error: {e}", "danger")
    return render_template("prestamos/form.html", prestamo=prestamo, libros=lista_lb, accion="Actualizar")


@bp.route("/prestamos/eliminar/<int:id_prestamo>", methods=["POST"])
def eliminar_prestamo(id_prestamo):
    try:
        prestamos.eliminar(id_prestamo)
        flash("Préstamo eliminado ✔", "success")
    except (RegistroNoEncontrado, Exception) as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_prestamos"))


@bp.route("/prestamos/truncar", methods=["POST"])
def truncar_prestamos():
    try:
        prestamos.truncar()
        flash("Tabla 'prestamos' truncada ✔", "warning")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for("main.lista_prestamos"))


# ════════════════════════════════════════════════════════════
#  HISTORIAL
# ════════════════════════════════════════════════════════════

@bp.route("/historial")
def historial():
    lineas = leer_historial(100)
    return render_template("historial.html", lineas=lineas)


@bp.route("/historial/limpiar", methods=["POST"])
def limpiar_hist():
    limpiar_historial()
    flash("Historial limpiado ✔", "warning")
    return redirect(url_for("main.historial"))


# ════════════════════════════════════════════════════════════
#  RESPALDOS
# ════════════════════════════════════════════════════════════

@bp.route("/respaldos")
def respaldos():
    archivos = listar_respaldos()
    return render_template("respaldos.html", archivos=archivos)


@bp.route("/respaldos/generar", methods=["POST"])
def crear_respaldo():
    try:
        archivo = generar_respaldo()
        flash(f"Respaldo generado: {archivo} ✔", "success")
    except Exception as e:
        flash(f"Error al generar respaldo: {e}", "danger")
    return redirect(url_for("main.respaldos"))


@bp.route("/respaldos/restaurar", methods=["POST"])
def restaurar():
    archivo = request.form.get("archivo")
    if not archivo:
        flash("Debes seleccionar un archivo.", "danger")
        return redirect(url_for("main.respaldos"))
    try:
        restaurar_respaldo(archivo)
        flash(f"Base de datos restaurada desde {archivo} ✔", "success")
    except Exception as e:
        flash(f"Error al restaurar: {e}", "danger")
    return redirect(url_for("main.respaldos"))
