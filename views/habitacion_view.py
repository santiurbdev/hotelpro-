class HabitacionView:

    def mostrar_menu(self):
        print("\n" + "=" * 48)
        print("         GESTIÓN DE HABITACIONES (HOTELPRO)")
        print("=" * 48)
        print("1. Listar todas las habitaciones")
        print("2. Buscar habitación por ID")
        print("3. Registrar nueva habitación")
        print("4. Actualizar habitación")
        print("5. Eliminar habitación")
        print("0. Salir / Volver")
        print("=" * 48)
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
            data["id_habitacion"] = pedir("ID Habitación", "id_habitacion", requerido=True)

        data["numero_habitacion"] = pedir("Número de habitación", "numero_habitacion", requerido=True)
        data["piso"] = pedir("Piso", "piso", requerido=True)
        data["orientacion"] = pedir("Orientación", "orientacion", requerido=False, limpiar_con_guion=True)
        data["estado_actual"] = pedir("Estado actual", "estado_actual", requerido=True)
        data["caracteristicas_especiales"] = pedir(
            "Características especiales",
            "caracteristicas_especiales",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["tarifa_base"] = pedir("Tarifa base", "tarifa_base", requerido=True)
        data["id_hotel"] = pedir("ID Hotel", "id_hotel", requerido=True)
        data["id_tipo_habitacion"] = pedir("ID Tipo Habitación", "id_tipo_habitacion", requerido=True)
        return data

    def pedir_id_habitacion(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID de la habitación a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_habitacion) -> bool:
        resp = input(f"¿Seguro que desea eliminar la habitación con ID {id_habitacion}? (s/n): ").strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_habitacion(self, habitacion: dict):
        print("\n" + "=" * 54)
        print("              DETALLE DE LA HABITACIÓN")
        print("=" * 54)
        print(f"ID Habitación            : {habitacion.get('id_habitacion')}")
        print(f"Número Habitación        : {habitacion.get('numero_habitacion') or 'N/A'}")
        print(f"Piso                     : {habitacion.get('piso') if habitacion.get('piso') is not None else 'N/A'}")
        print(f"Orientación              : {habitacion.get('orientacion') or 'N/A'}")
        print(f"Estado Actual            : {habitacion.get('estado_actual') or 'N/A'}")
        print(f"Características Especiales: {habitacion.get('caracteristicas_especiales') or 'N/A'}")
        print(f"Tarifa Base              : {habitacion.get('tarifa_base') if habitacion.get('tarifa_base') is not None else 'N/A'}")
        print(f"ID Hotel                 : {habitacion.get('id_hotel') if habitacion.get('id_hotel') is not None else 'N/A'}")
        print(f"ID Tipo Habitación       : {habitacion.get('id_tipo_habitacion') if habitacion.get('id_tipo_habitacion') is not None else 'N/A'}")
        print("=" * 54)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE HABITACIONES ---")
        if not rows:
            print("No hay habitaciones registradas.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Número':<10}",
            f"{'Piso':<6}",
            f"{'Orientación':<16}",
            f"{'Estado':<16}",
            f"{'Características':<28}",
            f"{'Tarifa Base':<13}",
            f"{'Hotel':<7}",
            f"{'Tipo Hab.':<10}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            id_h, num, piso, ori, est, car, tar, id_hotel, id_tipo = row[:9]

            fila = [
                f"{str(id_h or ''):<5}",
                f"{str(num or ''):<10}",
                f"{str(piso if piso is not None else 'N/A'):<6}",
                f"{str(ori or 'N/A'):<16}",
                f"{str(est or 'N/A'):<16}",
                f"{str(car or 'N/A'):<28}",
                f"{str(tar if tar is not None else 'N/A'):<13}",
                f"{str(id_hotel if id_hotel is not None else 'N/A'):<7}",
                f"{str(id_tipo if id_tipo is not None else 'N/A'):<10}",
            ]
            print(" | ".join(fila))