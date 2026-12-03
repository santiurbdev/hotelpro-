class SalonView:

    def mostrar_menu(self):
        print("\n" + "=" * 45)
        print("          GESTIÓN DE SALONES (HOTELPRO)")
        print("=" * 45)
        print("1. Listar todos los salones")
        print("2. Buscar salón por ID")
        print("3. Registrar nuevo salón")
        print("4. Actualizar salón")
        print("5. Eliminar salón")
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
            data["id_salon"] = pedir("ID Salón", "id_salon", requerido=True)

        data["nombre_salon"] = pedir("Nombre del salón", "nombre_salon", requerido=True)
        data["ubicacion_en_hotel"] = pedir("Ubicación en el hotel", "ubicacion_en_hotel", requerido=True)
        data["capacidad_maxima"] = pedir("Capacidad máxima", "capacidad_maxima", requerido=True)
        data["tamano_m2"] = pedir("Tamaño (m2)", "tamano_m2", requerido=True)
        data["id_hotel"] = pedir("ID Hotel", "id_hotel", requerido=True)
        return data

    def pedir_id_salon(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID del salón a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_salon) -> bool:
        resp = input(f"¿Seguro que desea eliminar el salón con ID {id_salon}? (s/n): ").strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_salon(self, salon: dict):
        print("\n" + "=" * 50)
        print("            DETALLE DEL SALÓN")
        print("=" * 50)
        print(f"ID Salón         : {salon.get('id_salon')}")
        print(f"Nombre Salón     : {salon.get('nombre_salon') or 'N/A'}")
        print(f"Ubicación        : {salon.get('ubicacion_en_hotel') or 'N/A'}")
        print(f"Capacidad Máxima : {salon.get('capacidad_maxima') if salon.get('capacidad_maxima') is not None else 'N/A'}")
        print(f"Tamaño (m2)      : {salon.get('tamano_m2') if salon.get('tamano_m2') is not None else 'N/A'}")
        print(f"ID Hotel         : {salon.get('id_hotel') if salon.get('id_hotel') is not None else 'N/A'}")
        print("=" * 50)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE SALONES ---")
        if not rows:
            print("No hay salones registrados.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Nombre Salón':<28}",
            f"{'Ubicación':<26}",
            f"{'Capacidad':<11}",
            f"{'Tamaño m2':<12}",
            f"{'ID Hotel':<10}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            id_s, nom, ubi, cap, tam, id_h = row[:6]

            fila = [
                f"{str(id_s or ''):<5}",
                f"{str(nom or ''):<28}",
                f"{str(ubi or 'N/A'):<26}",
                f"{str(cap if cap is not None else 'N/A'):<11}",
                f"{str(tam if tam is not None else 'N/A'):<12}",
                f"{str(id_h if id_h is not None else 'N/A'):<10}",
            ]
            print(" | ".join(fila))