# ============================================================
#  app/console/menu.py
#  Menú interactivo de consola — Sistema Biblioteca
# ============================================================

from app.models.biblioteca import autores, libros, prestamos
from app.utils.logger      import registrar, leer_historial, limpiar_historial
from app.utils.backup      import generar_respaldo, listar_respaldos, restaurar_respaldo
from app.exceptions        import ValidacionError, RegistroNoEncontrado


# ─── Utilidades de consola ────────────────────────────────────

def sep(titulo=""):
    print(f"\n{'─'*56}")
    if titulo:
        print(f"  {titulo}")
        print(f"{'─'*56}")

def pausa():
    input("\n  Presiona ENTER para continuar...")

def confirmar(pregunta: str) -> bool:
    return input(f"  {pregunta} (s/n): ").strip().lower() == "s"


# ════════════════════════════════════════════════════════════
#  AUTORES
# ════════════════════════════════════════════════════════════

def _mostrar_autores():
    datos = autores.obtener_todos()
    if not datos:
        print("  Sin registros.")
        return
    print(f"\n  {'ID':<5} {'Nombre':<18} {'Apellido':<18} {'Nacionalidad':<15} {'Nacimiento'}")
    print(f"  {'─'*70}")
    for a in datos:
        print(f"  {a['id_autor']:<5} {a['nombre']:<18} {a['apellido']:<18} "
              f"{str(a.get('nacionalidad') or '—'):<15} {str(a.get('fecha_nacimiento') or '—')}")

def menu_autores():
    while True:
        sep("AUTORES")
        print("  1. Ver todos       4. Eliminar")
        print("  2. Insertar        5. Truncar tabla")
        print("  3. Actualizar      0. Volver")
        sep()
        op = input("  Opción: ").strip()

        if op == "1":
            sep("LISTADO DE AUTORES")
            _mostrar_autores()
            pausa()

        elif op == "2":
            sep("INSERTAR AUTOR")
            try:
                nombre       = input("  Nombre       : ").strip()
                apellido     = input("  Apellido     : ").strip()
                nacionalidad = input("  Nacionalidad (opcional): ").strip() or None
                fecha        = input("  Nacimiento YYYY-MM-DD (opcional): ").strip() or None
                id_ = autores.insertar(nombre, apellido, nacionalidad, fecha)
                print(f"\n  ✔  Autor insertado — ID: {id_}")
            except (ValidacionError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "3":
            sep("ACTUALIZAR AUTOR")
            try:
                _mostrar_autores()
                id_ = int(input("\n  ID a actualizar: "))
                a   = autores.obtener_por_id(id_)
                print(f"  Editando: {a['nombre']} {a['apellido']}")
                nombre       = input(f"  Nombre [{a['nombre']}]: ").strip() or a["nombre"]
                apellido     = input(f"  Apellido [{a['apellido']}]: ").strip() or a["apellido"]
                nacionalidad = input(f"  Nacionalidad [{a.get('nacionalidad','')}]: ").strip() or a.get("nacionalidad")
                fecha        = input(f"  Nacimiento [{a.get('fecha_nacimiento','')}]: ").strip() or (str(a["fecha_nacimiento"]) if a.get("fecha_nacimiento") else None)
                autores.actualizar(id_, nombre, apellido, nacionalidad, fecha)
                print("  ✔  Actualizado correctamente")
            except (ValidacionError, RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "4":
            sep("ELIMINAR AUTOR")
            try:
                _mostrar_autores()
                id_ = int(input("\n  ID a eliminar: "))
                a   = autores.obtener_por_id(id_)
                if confirmar(f"¿Eliminar '{a['nombre']} {a['apellido']}'?"):
                    autores.eliminar(id_)
                    print("  ✔  Eliminado")
                else:
                    print("  Cancelado.")
            except (RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "5":
            sep("TRUNCAR TABLA AUTORES")
            print("  ⚠️  ADVERTENCIA: Se borrarán TODOS los autores.")
            if confirmar("¿Continuar?"):
                autores.truncar()
                print("  ✔  Tabla truncada")
            else:
                print("  Cancelado.")
            pausa()

        elif op == "0":
            break


# ════════════════════════════════════════════════════════════
#  LIBROS
# ════════════════════════════════════════════════════════════

def _mostrar_libros():
    datos = libros.obtener_todos()
    if not datos:
        print("  Sin registros.")
        return
    print(f"\n  {'ID':<5} {'Título':<28} {'Autor':<22} {'Año':<6} {'Stock':<6} {'Precio'}")
    print(f"  {'─'*80}")
    for l in datos:
        print(f"  {l['id_libro']:<5} {str(l['titulo'])[:27]:<28} "
              f"{str(l.get('autor_nombre','—'))[:21]:<22} "
              f"{str(l.get('anio_publicacion','—')):<6} {l['stock']:<6} ${l['precio']:.2f}")

def menu_libros():
    while True:
        sep("LIBROS")
        print("  1. Ver todos       4. Eliminar")
        print("  2. Insertar        5. Truncar tabla")
        print("  3. Actualizar      0. Volver")
        sep()
        op = input("  Opción: ").strip()

        if op == "1":
            sep("LISTADO DE LIBROS")
            _mostrar_libros()
            pausa()

        elif op == "2":
            sep("INSERTAR LIBRO")
            try:
                lista_aut = autores.obtener_todos()
                if lista_aut:
                    print("  Autores disponibles:")
                    for a in lista_aut:
                        print(f"    [{a['id_autor']}] {a['nombre']} {a['apellido']}")
                titulo    = input("  Título    : ").strip()
                id_autor  = input("  ID Autor (opcional): ").strip() or None
                genero    = input("  Género (opcional)  : ").strip() or None
                anio      = input("  Año (opcional)     : ").strip() or None
                stock     = input("  Stock              : ").strip()
                precio    = input("  Precio             : ").strip()
                id_ = libros.insertar(titulo, id_autor, genero, anio, stock, precio)
                print(f"\n  ✔  Libro insertado — ID: {id_}")
            except (ValidacionError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "3":
            sep("ACTUALIZAR LIBRO")
            try:
                _mostrar_libros()
                id_  = int(input("\n  ID a actualizar: "))
                lb   = libros.obtener_por_id(id_)
                titulo   = input(f"  Título [{lb['titulo']}]: ").strip() or lb["titulo"]
                id_autor = input(f"  ID Autor [{lb.get('id_autor','')}]: ").strip() or lb.get("id_autor")
                genero   = input(f"  Género [{lb.get('genero','')}]: ").strip() or lb.get("genero")
                anio     = input(f"  Año [{lb.get('anio_publicacion','')}]: ").strip() or lb.get("anio_publicacion")
                stock    = input(f"  Stock [{lb['stock']}]: ").strip() or lb["stock"]
                precio   = input(f"  Precio [{lb['precio']}]: ").strip() or lb["precio"]
                libros.actualizar(id_, titulo, id_autor, genero, anio, stock, precio)
                print("  ✔  Actualizado correctamente")
            except (ValidacionError, RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "4":
            sep("ELIMINAR LIBRO")
            try:
                _mostrar_libros()
                id_ = int(input("\n  ID a eliminar: "))
                lb  = libros.obtener_por_id(id_)
                if confirmar(f"¿Eliminar '{lb['titulo']}'?"):
                    libros.eliminar(id_)
                    print("  ✔  Eliminado")
                else:
                    print("  Cancelado.")
            except (RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "5":
            sep("TRUNCAR TABLA LIBROS")
            print("  ⚠️  Se borrarán TODOS los libros.")
            if confirmar("¿Continuar?"):
                libros.truncar()
                print("  ✔  Tabla truncada")
            else:
                print("  Cancelado.")
            pausa()

        elif op == "0":
            break


# ════════════════════════════════════════════════════════════
#  PRÉSTAMOS
# ════════════════════════════════════════════════════════════

def _mostrar_prestamos():
    datos = prestamos.obtener_todos()
    if not datos:
        print("  Sin registros.")
        return
    print(f"\n  {'ID':<5} {'Libro':<25} {'Usuario':<22} {'Fecha':<12} {'Dev.':<6}")
    print(f"  {'─'*75}")
    for p in datos:
        dev = "✔" if p["devuelto"] else "✘"
        print(f"  {p['id_prestamo']:<5} {str(p.get('libro_titulo',''))[:24]:<25} "
              f"{p['nombre_usuario'][:21]:<22} {str(p['fecha_prestamo']):<12} {dev}")

def menu_prestamos():
    while True:
        sep("PRÉSTAMOS")
        print("  1. Ver todos       4. Eliminar")
        print("  2. Registrar       5. Truncar tabla")
        print("  3. Actualizar      0. Volver")
        sep()
        op = input("  Opción: ").strip()

        if op == "1":
            sep("LISTADO DE PRÉSTAMOS")
            _mostrar_prestamos()
            pausa()

        elif op == "2":
            sep("REGISTRAR PRÉSTAMO")
            try:
                lista_lb = libros.obtener_todos()
                if lista_lb:
                    print("  Libros disponibles:")
                    for lb in lista_lb:
                        print(f"    [{lb['id_libro']}] {lb['titulo']} (stock: {lb['stock']})")
                id_libro  = int(input("  ID Libro  : "))
                usuario   = input("  Usuario   : ").strip()
                fecha_p   = input("  Fecha préstamo YYYY-MM-DD : ").strip()
                fecha_d   = input("  Fecha devolución YYYY-MM-DD (opcional): ").strip() or None
                id_ = prestamos.insertar(id_libro, usuario, fecha_p, fecha_d, False)
                print(f"\n  ✔  Préstamo registrado — ID: {id_}")
            except (ValidacionError, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "3":
            sep("ACTUALIZAR PRÉSTAMO")
            try:
                _mostrar_prestamos()
                id_  = int(input("\n  ID a actualizar: "))
                p    = prestamos.obtener_por_id(id_)
                usuario = input(f"  Usuario [{p['nombre_usuario']}]: ").strip() or p["nombre_usuario"]
                fecha_p = input(f"  Fecha préstamo [{p['fecha_prestamo']}]: ").strip() or str(p["fecha_prestamo"])
                fecha_d = input(f"  Fecha devolución [{p.get('fecha_devolucion','')}]: ").strip() or (str(p["fecha_devolucion"]) if p.get("fecha_devolucion") else None)
                dev_str = input(f"  ¿Devuelto? ({'s' if p['devuelto'] else 'n'}): ").strip() or ("s" if p["devuelto"] else "n")
                prestamos.actualizar(id_, p["id_libro"], usuario, fecha_p, fecha_d, dev_str == "s")
                print("  ✔  Actualizado correctamente")
            except (ValidacionError, RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "4":
            sep("ELIMINAR PRÉSTAMO")
            try:
                _mostrar_prestamos()
                id_ = int(input("\n  ID a eliminar: "))
                if confirmar(f"¿Eliminar préstamo ID {id_}?"):
                    prestamos.eliminar(id_)
                    print("  ✔  Eliminado")
                else:
                    print("  Cancelado.")
            except (RegistroNoEncontrado, ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "5":
            sep("TRUNCAR TABLA PRÉSTAMOS")
            print("  ⚠️  Se borrarán TODOS los préstamos.")
            if confirmar("¿Continuar?"):
                prestamos.truncar()
                print("  ✔  Tabla truncada")
            else:
                print("  Cancelado.")
            pausa()

        elif op == "0":
            break


# ════════════════════════════════════════════════════════════
#  HISTORIAL
# ════════════════════════════════════════════════════════════

def menu_historial():
    sep("HISTORIAL DE CAMBIOS  (últimas 60 entradas)")
    lineas = leer_historial(60)
    if not lineas:
        print("  El historial está vacío.")
    else:
        for linea in lineas:
            print(" ", linea.rstrip())
    print()
    if confirmar("¿Limpiar historial?"):
        limpiar_historial()
        print("  ✔  Historial limpiado")
    pausa()


# ════════════════════════════════════════════════════════════
#  RESPALDOS
# ════════════════════════════════════════════════════════════

def menu_respaldos():
    while True:
        sep("RESPALDOS Y RESTAURACIÓN")
        print("  1. Generar respaldo (.json)")
        print("  2. Listar respaldos disponibles")
        print("  3. Restaurar desde un respaldo")
        print("  0. Volver")
        sep()
        op = input("  Opción: ").strip()

        if op == "1":
            try:
                archivo = generar_respaldo()
                print(f"\n  ✔  Respaldo guardado:\n     {archivo}")
            except Exception as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "2":
            archivos = listar_respaldos()
            sep("RESPALDOS DISPONIBLES")
            if not archivos:
                print("  No hay respaldos.")
            else:
                for i, a in enumerate(archivos, 1):
                    print(f"  {i:>2}. {a}")
            pausa()

        elif op == "3":
            archivos = listar_respaldos()
            if not archivos:
                print("  No hay respaldos disponibles.")
                pausa()
                continue
            sep("SELECCIONAR RESPALDO")
            for i, a in enumerate(archivos, 1):
                print(f"  {i:>2}. {a}")
            try:
                idx = int(input("\n  Número del respaldo: ")) - 1
                if not (0 <= idx < len(archivos)):
                    print("  Número inválido.")
                    pausa()
                    continue
                print(f"\n  ⚠️  Se sobreescribirán los datos actuales con '{archivos[idx]}'")
                if confirmar("¿Restaurar?"):
                    restaurar_respaldo(archivos[idx])
                    print("  ✔  Base de datos restaurada")
                else:
                    print("  Cancelado.")
            except (ValueError, Exception) as e:
                print(f"\n  ✘  Error: {e}")
            pausa()

        elif op == "0":
            break


# ════════════════════════════════════════════════════════════
#  MENÚ PRINCIPAL
# ════════════════════════════════════════════════════════════

def iniciar_menu():
    while True:
        print("\n")
        print("  ╔══════════════════════════════════╗")
        print("  ║     SISTEMA BIBLIOTECA v1.0      ║")
        print("  ╠══════════════════════════════════╣")
        print("  ║  1. Autores                      ║")
        print("  ║  2. Libros                       ║")
        print("  ║  3. Préstamos                    ║")
        print("  ║  4. Historial de cambios         ║")
        print("  ║  5. Respaldos y restauración     ║")
        print("  ║  0. Salir                        ║")
        print("  ╚══════════════════════════════════╝")

        op = input("  Opción: ").strip()

        if   op == "1": menu_autores()
        elif op == "2": menu_libros()
        elif op == "3": menu_prestamos()
        elif op == "4": menu_historial()
        elif op == "5": menu_respaldos()
        elif op == "0":
            print("\n  Hasta luego.\n")
            break
        else:
            print("  Opción no válida.")
