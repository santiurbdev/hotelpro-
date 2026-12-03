class EmpleadoView:

    def mostrar_menu(self):
        print("\n" + "=" * 46)
        print("         GESTIÓN DE EMPLEADOS (HOTELPRO)")
        print("=" * 46)
        print("1. Listar todos los empleados")
        print("2. Buscar empleado por ID")
        print("3. Registrar nuevo empleado")
        print("4. Actualizar empleado")
        print("5. Eliminar empleado")
        print("0. Salir / Volver")
        print("=" * 46)
        return input("Seleccione una opción: ").strip()

    def mostrar_mensaje(self, mensaje: str):
        print(f"\n[INFO] {mensaje}")

    def mostrar_error(self, error: str):
        print(f"\n[ERROR] {error}")

    def pausar(self):
        input("\nPresione ENTER para continuar...")

    # ── Métodos equivalentes para el controlador ──────────────────
    def get_form_data(self, incluir_id: bool = True, valores_actuales: dict | None = None) -> dict:
        actual = valores_actuales or {}

        def pedir(etiqueta: str, clave: str, requerido: bool = False, limpiar_con_guion: bool = False):
            defecto = actual.get(clave)
            sufijo = f" [{defecto}]" if defecto not in (None, "") else " [N/A]" if not requerido else ""
            while True:
                valor = input(f"{etiqueta}{sufijo}: ").strip()
                if valor == "" and defecto not in (None, ""):
                    return str(defecto)
                if limpiar_con_guion and valor in ("-", "n/a", "N/A"):
                    return None
                if valor == "" and requerido:
                    print("  -> Este campo es obligatorio.")
                    continue
                return valor if valor != "" else None

        data = {}
        if incluir_id:
            data["id_empleado"] = pedir("ID Empleado", "id_empleado", requerido=True)

        data["nombre"] = pedir("Nombre", "nombre", requerido=True)
        data["apellido"] = pedir("Apellido", "apellido", requerido=True)
        data["DNI"] = pedir("DNI", "DNI", requerido=True)
        data["telefono"] = pedir("Teléfono", "telefono", requerido=False, limpiar_con_guion=True)
        data["correo_electronico"] = pedir("Correo electrónico", "correo_electronico", requerido=True)
        data["cargo"] = pedir("Cargo", "cargo", requerido=True)
        data["fecha_contratacion"] = pedir("Fecha contratación (YYYY-MM-DD)", "fecha_contratacion", requerido=True)
        data["id_hotel"] = pedir("ID Hotel", "id_hotel", requerido=True)
        return data

    def pedir_id_empleado(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID del empleado a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_empleado) -> bool:
        resp = input(f"¿Seguro que desea eliminar el empleado con ID {id_empleado}? (s/n): ").strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_empleado(self, empleado: dict):
        print("\n" + "=" * 54)
        print("              DETALLE DEL EMPLEADO")
        print("=" * 54)
        print(f"ID Empleado        : {empleado.get('id_empleado')}")
        print(f"Nombre             : {empleado.get('nombre') or 'N/A'}")
        print(f"Apellido           : {empleado.get('apellido') or 'N/A'}")
        print(f"DNI                : {empleado.get('DNI') or 'N/A'}")
        print(f"Teléfono           : {empleado.get('telefono') or 'N/A'}")
        print(f"Correo electrónico : {empleado.get('correo_electronico') or 'N/A'}")
        print(f"Cargo              : {empleado.get('cargo') or 'N/A'}")
        print(f"Fecha contratación : {empleado.get('fecha_contratacion') if empleado.get('fecha_contratacion') is not None else 'N/A'}")
        print(f"ID Hotel           : {empleado.get('id_hotel') if empleado.get('id_hotel') is not None else 'N/A'}")
        print("=" * 54)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE EMPLEADOS ---")
        if not rows:
            print("No hay empleados registrados.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Nombre':<16}",
            f"{'Apellido':<16}",
            f"{'DNI':<14}",
            f"{'Teléfono':<15}",
            f"{'Correo':<28}",
            f"{'Cargo':<18}",
            f"{'Contratación':<14}",
            f"{'Hotel':<7}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            id_e, nom, ape, dni, tel, correo, cargo, fecha_c, id_hotel = row[:9]

            fila = [
                f"{str(id_e or ''):<5}",
                f"{str(nom or ''):<16}",
                f"{str(ape or ''):<16}",
                f"{str(dni or ''):<14}",
                f"{str(tel or 'N/A'):<15}",
                f"{str(correo or ''):<28}",
                f"{str(cargo or ''):<18}",
                f"{str(fecha_c if fecha_c is not None else 'N/A'):<14}",
                f"{str(id_hotel if id_hotel is not None else 'N/A'):<7}",
            ]
            print(" | ".join(fila))