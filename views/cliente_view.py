class ClienteView:

    def mostrar_menu(self):
        print("\n" + "=" * 45)
        print("         GESTIÓN DE CLIENTES (HOTELPRO)")
        print("=" * 45)
        print("1. Listar todos los clientes")
        print("2. Buscar cliente por ID")
        print("3. Registrar nuevo cliente")
        print("4. Actualizar cliente")
        print("5. Eliminar cliente")
        print("0. Salir / Volver")
        print("=" * 45)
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
            data["id_cliente"] = pedir("ID Cliente", "id_cliente", requerido=True)

        data["nombre"] = pedir("Nombre", "nombre", requerido=True)
        data["apellido"] = pedir("Apellido", "apellido", requerido=True)
        data["DNI"] = pedir("DNI", "DNI", requerido=True)
        data["nacionalidad"] = pedir("Nacionalidad", "nacionalidad", requerido=True)
        data["fecha_nacimiento"] = pedir("Fecha nacimiento (YYYY-MM-DD)", "fecha_nacimiento", requerido=True)
        data["direccion"] = pedir("Dirección", "direccion", requerido=True)
        data["telefono"] = pedir("Teléfono", "telefono", requerido=True)
        data["correo_electronico"] = pedir("Correo electrónico", "correo_electronico", requerido=True)
        data["preferencias_especiales"] = pedir(
            "Preferencias especiales (opcional)",
            "preferencias_especiales",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["id_nivel_fidelizacion"] = pedir(
            "ID Nivel fidelización (opcional)",
            "id_nivel_fidelizacion",
            requerido=False,
            limpiar_con_guion=True,
        )
        return data

    def pedir_id_cliente(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID del cliente a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_cliente) -> bool:
        resp = input(f"¿Seguro que desea eliminar al cliente con ID {id_cliente}? (s/n): ").strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_cliente(self, cliente: dict):
        id_nivel = cliente.get("id_nivel_fidelizacion")
        nivel_nombre = cliente.get("nivel_fidelizacion")

        print("\n" + "=" * 50)
        print("           DETALLE DEL CLIENTE")
        print("=" * 50)
        print(f"ID Cliente       : {cliente.get('id_cliente')}")
        print(f"Nombre           : {cliente.get('nombre')}")
        print(f"Apellido         : {cliente.get('apellido')}")
        print(f"DNI              : {cliente.get('DNI')}")
        print(f"Nacionalidad     : {cliente.get('nacionalidad') or 'N/A'}")
        print(f"Fecha Nacimiento : {cliente.get('fecha_nacimiento') or 'N/A'}")
        print(f"Dirección        : {cliente.get('direccion') or 'N/A'}")
        print(f"Teléfono         : {cliente.get('telefono') or 'N/A'}")
        print(f"Correo           : {cliente.get('correo_electronico') or 'N/A'}")
        print(f"Preferencias     : {cliente.get('preferencias_especiales') or 'N/A'}")
        print(f"ID Nivel         : {id_nivel if id_nivel is not None else 'N/A'}")
        print(f"Nivel Fideliz.   : {nivel_nombre or 'N/A'}")
        print("=" * 50)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE CLIENTES ---")
        if not rows:
            print("No hay clientes registrados.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Nombre':<22}",
            f"{'Apellido':<22}",
            f"{'DNI':<15}",
            f"{'Teléfono':<16}",
            f"{'Correo':<34}",
            f"{'Nivel':<16}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            if len(row) >= 12:
                id_c, nom, ape, dni, _, _, _, tel, cor, _, _, nivel = row[:12]
            else:
                id_c, nom, ape, dni, tel, cor, nivel = row[:7]

            fila = [
                f"{str(id_c or ''):<5}",
                f"{str(nom or ''):<22}",
                f"{str(ape or ''):<22}",
                f"{str(dni or ''):<15}",
                f"{str(tel or 'N/A'):<16}",
                f"{str(cor or 'N/A'):<34}",
                f"{str(nivel or 'N/A'):<16}",
            ]
            print(" | ".join(fila))