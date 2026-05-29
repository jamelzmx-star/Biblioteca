# ============================================================
#  Punto de entrada — elige entre consola o interfaz web
# ============================================================

from app.database.connection import inicializar_pool
from app.utils.logger        import registrar


def seleccionar_modo():
    print("\n")
    print("  ╔══════════════════════════════════╗")
    print("  ║     SISTEMA BIBLIOTECA v1.0      ║")
    print("  ╠══════════════════════════════════╣")
    print("  ║  1. Consola (terminal)           ║")
    print("  ║  2. Web  (http://localhost:5000) ║")
    print("  ╚══════════════════════════════════╝")
    return input("  Selecciona modo: ").strip()


def main():
    # ── 1. Inicializar pool de conexiones ────────────────────
    try:
        inicializar_pool()
        registrar("INFO", "Aplicación iniciada")
    except Exception as e:
        print(f"\n  ✘  Error al conectar con la base de datos:\n     {e}")
        print("\n  Verifica que XAMPP (MySQL) esté corriendo y que la DB 'biblioteca' exista.")
        return

    # ── 2. Seleccionar modo ──────────────────────────────────
    modo = seleccionar_modo()

    if modo == "1":
        # ── Modo consola ─────────────────────────────────────
        from app.console.menu import iniciar_menu
        iniciar_menu()

    elif modo == "2":
        # ── Modo web ─────────────────────────────────────────
        from app.web.app_flask import crear_app
        app = crear_app()
        print("\n  ✔  Servidor iniciado en  http://localhost:5000")
        print("     Presiona  Ctrl+C  para detenerlo.\n")
        app.run(debug=True, use_reloader=False)

    else:
        print("  Opción no válida. Cerrando.")

    registrar("INFO", "Aplicación cerrada")


if __name__ == "__main__":
    main()
