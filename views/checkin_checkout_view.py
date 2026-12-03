class CheckinCheckoutView:

    def mostrar_menu(self):
        print("\n" + "=" * 52)
        print("       GESTIÓN DE CHECK-IN / CHECK-OUT (HOTELPRO)")
        print("=" * 52)
        print("1. Listar todos los registros de check-in / check-out")
        print("2. Buscar registro por ID")
        print("3. Registrar nuevo check-in / check-out")
        print("4. Actualizar registro de check-in / check-out")
        print("5. Eliminar registro de check-in / check-out")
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

        for clave_dt, clave_fecha, clave_hora in (
            ("fecha_hora_llegada_real", "fecha_llegada_real", "hora_llegada_real"),
            ("fecha_hora_salida_real", "fecha_salida_real", "hora_salida_real"),
        ):
            raw_dt = actual.get(clave_dt)
            if raw_dt is not None and str(raw_dt).strip():
                texto_dt = str(raw_dt).strip()
                partes = texto_dt.replace("T", " ").split(" ")
                if clave_fecha not in actual:
                    actual[clave_fecha] = partes[0]
                if clave_hora not in actual and len(partes) > 1 and partes[1]:
                    hh_mm = partes[1].split(":")
                    actual[clave_hora] = (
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
            data["id_checkin_checkout"] = pedir("ID Check-in/Check-out", "id_checkin_checkout", requerido=True)

        data["fecha_llegada_real"] = pedir(
            "Fecha llegada real (YYYY-MM-DD)",
            "fecha_llegada_real",
            requerido=True,
        )
        data["hora_llegada_real"] = pedir(
            "Hora llegada real (HH:MM)",
            "hora_llegada_real",
            requerido=True,
        )
        data["fecha_salida_real"] = pedir(
            "Fecha salida real (YYYY-MM-DD)",
            "fecha_salida_real",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["hora_salida_real"] = pedir(
            "Hora salida real (HH:MM)",
            "hora_salida_real",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["forma_pago"] = pedir("Forma de pago", "forma_pago", requerido=True)
        data["deposito_garantia"] = pedir("Depósito garantía", "deposito_garantia", requerido=True)
        data["observaciones"] = pedir(
            "Observaciones",
            "observaciones",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["id_reserva"] = pedir("ID Reserva", "id_reserva", requerido=True)
        data["id_habitacion"] = pedir("ID Habitación", "id_habitacion", requerido=True)
        data["id_empleado"] = pedir("ID Empleado", "id_empleado", requerido=True)
        return data

    def pedir_id_checkin_checkout(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID del registro de check-in/check-out a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_checkin_checkout) -> bool:
        resp = input(
            f"¿Seguro que desea eliminar el registro de check-in/check-out con ID {id_checkin_checkout}? (s/n): "
        ).strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_checkin_checkout(self, registro: dict):
        print("\n" + "=" * 60)
        print("              DETALLE DE CHECK-IN / CHECK-OUT")
        print("=" * 60)
        print(f"ID Check-in/Check-out  : {registro.get('id_checkin_checkout')}")
        print(
            f"Fecha/hora llegada real: "
            f"{registro.get('fecha_hora_llegada_real') if registro.get('fecha_hora_llegada_real') is not None else 'N/A'}"
        )
        print(
            f"Fecha/hora salida real : "
            f"{registro.get('fecha_hora_salida_real') if registro.get('fecha_hora_salida_real') is not None else 'N/A'}"
        )
        print(f"Forma de pago          : {registro.get('forma_pago') or 'N/A'}")
        print(
            f"Depósito garantía      : "
            f"{registro.get('deposito_garantia') if registro.get('deposito_garantia') is not None else 'N/A'}"
        )
        print(f"Observaciones          : {registro.get('observaciones') or 'N/A'}")
        print(
            f"ID Reserva             : "
            f"{registro.get('id_reserva') if registro.get('id_reserva') is not None else 'N/A'}"
        )
        print(
            f"ID Habitación          : "
            f"{registro.get('id_habitacion') if registro.get('id_habitacion') is not None else 'N/A'}"
        )
        print(
            f"ID Empleado            : "
            f"{registro.get('id_empleado') if registro.get('id_empleado') is not None else 'N/A'}"
        )
        print("=" * 60)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE CHECK-IN / CHECK-OUT ---")
        if not rows:
            print("No hay registros de check-in / check-out.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Llegada Real':<20}",
            f"{'Salida Real':<20}",
            f"{'Forma Pago':<16}",
            f"{'Depósito Gar.':<14}",
            f"{'Observaciones':<26}",
            f"{'Reserva':<8}",
            f"{'Habitación':<11}",
            f"{'Empleado':<9}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            (
                id_cc,
                f_lleg,
                f_sal,
                forma_pago,
                deposito,
                obs,
                id_res,
                id_hab,
                id_emp,
            ) = row[:9]

            fila = [
                f"{str(id_cc or ''):<5}",
                f"{str(f_lleg if f_lleg is not None else 'N/A'):<20}",
                f"{str(f_sal if f_sal is not None else 'N/A'):<20}",
                f"{str(forma_pago or 'N/A'):<16}",
                f"{str(deposito if deposito is not None else 'N/A'):<14}",
                f"{str(obs or 'N/A'):<26}",
                f"{str(id_res if id_res is not None else 'N/A'):<8}",
                f"{str(id_hab if id_hab is not None else 'N/A'):<11}",
                f"{str(id_emp if id_emp is not None else 'N/A'):<9}",
            ]
            print(" | ".join(fila))