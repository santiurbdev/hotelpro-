class HotelView:

    def mostrar_menu(self):
        print("\n" + "=" * 45)
        print("          GESTIÓN DE HOTELES (HOTELPRO)")
        print("=" * 45)
        print("1. Listar todos los hoteles")
        print("2. Buscar hotel por ID")
        print("3. Registrar nuevo hotel")
        print("4. Actualizar hotel")
        print("5. Eliminar hotel")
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
            data["id_hotel"] = pedir("ID Hotel", "id_hotel", requerido=True)

        data["nombre"] = pedir("Nombre", "nombre", requerido=True)
        data["categoria_estrellas"] = pedir("Categoría estrellas (1-5)", "categoria_estrellas", requerido=True)
        data["direccion"] = pedir("Dirección", "direccion", requerido=True)
        data["telefono"] = pedir("Teléfono", "telefono", requerido=True)
        data["correo_electronico"] = pedir("Correo electrónico", "correo_electronico", requerido=True)
        data["anio_inauguracion"] = pedir("Año inauguración", "anio_inauguracion", requerido=True)
        data["numero_total_habitaciones"] = pedir(
            "Número total habitaciones", "numero_total_habitaciones", requerido=True
        )
        data["hora_checkin"] = pedir("Hora check-in (HH:MM:SS)", "hora_checkin", requerido=True)
        data["hora_checkout"] = pedir("Hora check-out (HH:MM:SS)", "hora_checkout", requerido=True)
        data["id_gerente"] = pedir(
            "ID Gerente (opcional)",
            "id_gerente",
            requerido=False,
            limpiar_con_guion=True,
        )
        return data

    def pedir_id_hotel(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID del hotel a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_hotel) -> bool:
        resp = input(f"¿Seguro que desea eliminar el hotel con ID {id_hotel}? (s/n): ").strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_hotel(self, hotel: dict):
        id_gerente = hotel.get("id_gerente")

        print("\n" + "=" * 50)
        print("            DETALLE DEL HOTEL")
        print("=" * 50)
        print(f"ID Hotel         : {hotel.get('id_hotel')}")
        print(f"Nombre           : {hotel.get('nombre')}")
        print(f"Estrellas        : {hotel.get('categoria_estrellas') if hotel.get('categoria_estrellas') is not None else 'N/A'}")
        print(f"Dirección        : {hotel.get('direccion') or 'N/A'}")
        print(f"Teléfono         : {hotel.get('telefono') or 'N/A'}")
        print(f"Correo           : {hotel.get('correo_electronico') or 'N/A'}")
        print(f"Año Inauguración : {hotel.get('anio_inauguracion') if hotel.get('anio_inauguracion') is not None else 'N/A'}")
        print(f"Total Habitac.   : {hotel.get('numero_total_habitaciones') if hotel.get('numero_total_habitaciones') is not None else 'N/A'}")
        print(f"Hora Check-in    : {hotel.get('hora_checkin') or 'N/A'}")
        print(f"Hora Check-out   : {hotel.get('hora_checkout') or 'N/A'}")
        print(f"ID Gerente       : {id_gerente if id_gerente is not None else 'N/A'}")
        print("=" * 50)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE HOTELES ---")
        if not rows:
            print("No hay hoteles registrados.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Nombre':<32}",
            f"{'Est.':<5}",
            f"{'Teléfono':<16}",
            f"{'Correo':<34}",
            f"{'Hab.':<6}",
            f"{'Gerente':<8}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            if len(row) >= 11:
                id_h, nom, est, _, tel, cor, _, hab, _, _, ger = row[:11]
            else:
                id_h, nom, est, tel, cor, hab, ger = row[:7]

            fila = [
                f"{str(id_h or ''):<5}",
                f"{str(nom or ''):<32}",
                f"{str(est if est is not None else 'N/A'):<5}",
                f"{str(tel or 'N/A'):<16}",
                f"{str(cor or 'N/A'):<34}",
                f"{str(hab if hab is not None else 'N/A'):<6}",
                f"{str(ger if ger is not None else 'N/A'):<8}",
            ]
            print(" | ".join(fila))