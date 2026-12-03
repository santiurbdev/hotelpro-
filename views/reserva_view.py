class ReservaView:

    def mostrar_menu(self):
        print("\n" + "=" * 46)
        print("         GESTIÓN DE RESERVAS (HOTELPRO)")
        print("=" * 46)
        print("1. Listar todas las reservas")
        print("2. Buscar reserva por ID")
        print("3. Registrar nueva reserva")
        print("4. Actualizar reserva")
        print("5. Eliminar reserva")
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
        actual = dict(valores_actuales or {})

        raw_dt = actual.get("fecha_creacion")
        if raw_dt is not None and str(raw_dt).strip():
            texto_dt = str(raw_dt).strip()
            partes = texto_dt.replace("T", " ").split(" ")
            if "fecha_creacion_dia" not in actual:
                actual["fecha_creacion_dia"] = partes[0]
            if "hora_creacion" not in actual and len(partes) > 1 and partes[1]:
                hh_mm = partes[1].split(":")
                actual["hora_creacion"] = (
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
            data["id_reserva"] = pedir("ID Reserva", "id_reserva", requerido=True)

        data["fecha_creacion_dia"] = pedir(
            "Fecha creación (YYYY-MM-DD)",
            "fecha_creacion_dia",
            requerido=True,
        )
        data["hora_creacion"] = pedir(
            "Hora creación (HH:MM)",
            "hora_creacion",
            requerido=True,
        )
        data["fecha_llegada"] = pedir("Fecha llegada (YYYY-MM-DD)", "fecha_llegada", requerido=True)
        data["fecha_salida"] = pedir("Fecha salida (YYYY-MM-DD)", "fecha_salida", requerido=True)
        data["numero_noches"] = pedir("Número de noches", "numero_noches", requerido=True)
        data["numero_adultos"] = pedir("Número de adultos", "numero_adultos", requerido=True)
        data["numero_ninos"] = pedir("Número de niños", "numero_ninos", requerido=False)
        data["deposito_recibido"] = pedir("Depósito recibido", "deposito_recibido", requerido=True)
        data["metodo_pago_deposito"] = pedir(
            "Método pago depósito",
            "metodo_pago_deposito",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["solicitudes_especiales"] = pedir(
            "Solicitudes especiales",
            "solicitudes_especiales",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["estado_reserva"] = pedir("Estado reserva", "estado_reserva", requerido=True)
        data["id_cliente"] = pedir("ID Cliente", "id_cliente", requerido=True)
        data["id_tipo_habitacion"] = pedir("ID Tipo Habitación", "id_tipo_habitacion", requerido=True)
        data["id_tarifa"] = pedir("ID Tarifa", "id_tarifa", requerido=True)
        return data

    def pedir_id_reserva(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID de la reserva a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_reserva) -> bool:
        resp = input(f"¿Seguro que desea eliminar la reserva con ID {id_reserva}? (s/n): ").strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_reserva(self, reserva: dict):
        print("\n" + "=" * 58)
        print("                 DETALLE DE LA RESERVA")
        print("=" * 58)
        print(f"ID Reserva             : {reserva.get('id_reserva')}")
        print(f"Fecha creación         : {reserva.get('fecha_creacion') if reserva.get('fecha_creacion') is not None else 'N/A'}")
        print(f"Fecha llegada          : {reserva.get('fecha_llegada') if reserva.get('fecha_llegada') is not None else 'N/A'}")
        print(f"Fecha salida           : {reserva.get('fecha_salida') if reserva.get('fecha_salida') is not None else 'N/A'}")
        print(f"Número de noches       : {reserva.get('numero_noches') if reserva.get('numero_noches') is not None else 'N/A'}")
        print(f"Número de adultos      : {reserva.get('numero_adultos') if reserva.get('numero_adultos') is not None else 'N/A'}")
        print(f"Número de niños        : {reserva.get('numero_ninos') if reserva.get('numero_ninos') is not None else 'N/A'}")
        print(f"Depósito recibido      : {reserva.get('deposito_recibido') if reserva.get('deposito_recibido') is not None else 'N/A'}")
        print(f"Método pago depósito   : {reserva.get('metodo_pago_deposito') or 'N/A'}")
        print(f"Solicitudes especiales : {reserva.get('solicitudes_especiales') or 'N/A'}")
        print(f"Estado reserva         : {reserva.get('estado_reserva') or 'N/A'}")
        print(f"ID Cliente             : {reserva.get('id_cliente') if reserva.get('id_cliente') is not None else 'N/A'}")
        print(f"ID Tipo Habitación     : {reserva.get('id_tipo_habitacion') if reserva.get('id_tipo_habitacion') is not None else 'N/A'}")
        print(f"ID Tarifa              : {reserva.get('id_tarifa') if reserva.get('id_tarifa') is not None else 'N/A'}")
        print("=" * 58)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE RESERVAS ---")
        if not rows:
            print("No hay reservas registradas.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Creación':<20}",
            f"{'Llegada':<12}",
            f"{'Salida':<12}",
            f"{'Noches':<7}",
            f"{'Adultos':<8}",
            f"{'Niños':<6}",
            f"{'Depósito':<12}",
            f"{'Método Pago':<18}",
            f"{'Solicitudes':<24}",
            f"{'Estado':<15}",
            f"{'Cliente':<8}",
            f"{'Tipo Hab.':<10}",
            f"{'Tarifa':<8}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            (
                id_r,
                f_crea,
                f_lleg,
                f_sal,
                noches,
                adultos,
                ninos,
                deposito,
                met_pago,
                solicitudes,
                estado,
                id_cli,
                id_tipo,
                id_tar,
            ) = row[:14]

            fila = [
                f"{str(id_r or ''):<5}",
                f"{str(f_crea if f_crea is not None else 'N/A'):<20}",
                f"{str(f_lleg if f_lleg is not None else 'N/A'):<12}",
                f"{str(f_sal if f_sal is not None else 'N/A'):<12}",
                f"{str(noches if noches is not None else 'N/A'):<7}",
                f"{str(adultos if adultos is not None else 'N/A'):<8}",
                f"{str(ninos if ninos is not None else 'N/A'):<6}",
                f"{str(deposito if deposito is not None else 'N/A'):<12}",
                f"{str(met_pago or 'N/A'):<18}",
                f"{str(solicitudes or 'N/A'):<24}",
                f"{str(estado or 'N/A'):<15}",
                f"{str(id_cli if id_cli is not None else 'N/A'):<8}",
                f"{str(id_tipo if id_tipo is not None else 'N/A'):<10}",
                f"{str(id_tar if id_tar is not None else 'N/A'):<8}",
            ]
            print(" | ".join(fila))