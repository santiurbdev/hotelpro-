class ConsumoServicioView:

    def mostrar_menu(self):
        print("\n" + "=" * 52)
        print("     GESTIÓN DE CONSUMO DE SERVICIOS (HOTELPRO)")
        print("=" * 52)
        print("1. Listar todos los consumos de servicio")
        print("2. Buscar consumo por ID")
        print("3. Registrar nuevo consumo de servicio")
        print("4. Actualizar consumo de servicio")
        print("5. Eliminar consumo de servicio")
        print("0. Salir / Volver")
        print("=" * 52)
        return input("Seleccione una opción: ").strip()

    def mostrar_mensaje(self, mensaje: str):
        print(f"\n[INFO] {mensaje}")

    def mostrar_error(self, error: str):
        print(f"\n[ERROR] {error}")

    def pausar(self):
        input("\nPresione ENTER para continuar...")

    # ── Métodos equivalentes para el controlador ──────────────────
    def get_form_data(self, incluir_id: bool = True, valores_actuales: dict | None = None) -> dict:
        actual = dict(valores_actuales or {})

        raw_dt = actual.get("fecha_hora_consumo")
        if raw_dt is not None and str(raw_dt).strip():
            texto_dt = str(raw_dt).strip()
            partes = texto_dt.replace("T", " ").split(" ")
            if "fecha_consumo" not in actual:
                actual["fecha_consumo"] = partes[0]
            if "hora_consumo" not in actual and len(partes) > 1 and partes[1]:
                hh_mm = partes[1].split(":")
                actual["hora_consumo"] = (
                    f"{hh_mm[0]}:{hh_mm[1]}" if len(hh_mm) >= 2 else partes[1]
                )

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
            data["id_consumo"] = pedir("ID Consumo", "id_consumo", requerido=True)

        data["fecha_consumo"] = pedir("Fecha consumo (YYYY-MM-DD)", "fecha_consumo", requerido=True)
        data["hora_consumo"] = pedir("Hora consumo (HH:MM)", "hora_consumo", requerido=True)
        data["cantidad"] = pedir("Cantidad", "cantidad", requerido=True)
        data["precio_aplicado"] = pedir("Precio aplicado", "precio_aplicado", requerido=True)
        data["observaciones"] = pedir(
            "Observaciones",
            "observaciones",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["id_cliente"] = pedir("ID Cliente", "id_cliente", requerido=True)
        data["id_habitacion"] = pedir("ID Habitación", "id_habitacion", requerido=True)
        data["id_servicio_adicional"] = pedir(
            "ID Servicio Adicional",
            "id_servicio_adicional",
            requerido=True,
        )
        data["id_empleado"] = pedir("ID Empleado", "id_empleado", requerido=True)
        return data

    def pedir_id_consumo(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID del consumo a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_consumo) -> bool:
        resp = input(f"¿Seguro que desea eliminar el consumo con ID {id_consumo}? (s/n): ").strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_consumo(self, consumo: dict):
        print("\n" + "=" * 62)
        print("              DETALLE DE CONSUMO DE SERVICIO")
        print("=" * 62)
        print(f"ID Consumo             : {consumo.get('id_consumo')}")
        print(
            f"Fecha/hora consumo     : "
            f"{consumo.get('fecha_hora_consumo') if consumo.get('fecha_hora_consumo') is not None else 'N/A'}"
        )
        print(
            f"Cantidad               : "
            f"{consumo.get('cantidad') if consumo.get('cantidad') is not None else 'N/A'}"
        )
        print(
            f"Precio aplicado        : "
            f"{consumo.get('precio_aplicado') if consumo.get('precio_aplicado') is not None else 'N/A'}"
        )
        print(f"Observaciones          : {consumo.get('observaciones') or 'N/A'}")
        print(
            f"ID Cliente             : "
            f"{consumo.get('id_cliente') if consumo.get('id_cliente') is not None else 'N/A'}"
        )
        print(
            f"ID Habitación          : "
            f"{consumo.get('id_habitacion') if consumo.get('id_habitacion') is not None else 'N/A'}"
        )
        print(
            f"ID Servicio Adicional : "
            f"{consumo.get('id_servicio_adicional') if consumo.get('id_servicio_adicional') is not None else 'N/A'}"
        )
        print(
            f"ID Empleado            : "
            f"{consumo.get('id_empleado') if consumo.get('id_empleado') is not None else 'N/A'}"
        )
        print("=" * 62)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE CONSUMOS DE SERVICIO ---")
        if not rows:
            print("No hay consumos de servicio registrados.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Fecha/Hora':<20}",
            f"{'Cant.':<6}",
            f"{'Precio Aplic.':<14}",
            f"{'Observaciones':<26}",
            f"{'Cliente':<8}",
            f"{'Habitación':<11}",
            f"{'Serv. Adic.':<12}",
            f"{'Empleado':<9}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            (
                id_c,
                f_hora,
                cant,
                precio,
                obs,
                id_cli,
                id_hab,
                id_serv,
                id_emp,
            ) = row[:9]

            fila = [
                f"{str(id_c or ''):<5}",
                f"{str(f_hora if f_hora is not None else 'N/A'):<20}",
                f"{str(cant if cant is not None else 'N/A'):<6}",
                f"{str(precio if precio is not None else 'N/A'):<14}",
                f"{str(obs or 'N/A'):<26}",
                f"{str(id_cli if id_cli is not None else 'N/A'):<8}",
                f"{str(id_hab if id_hab is not None else 'N/A'):<11}",
                f"{str(id_serv if id_serv is not None else 'N/A'):<12}",
                f"{str(id_emp if id_emp is not None else 'N/A'):<9}",
            ]
            print(" | ".join(fila))