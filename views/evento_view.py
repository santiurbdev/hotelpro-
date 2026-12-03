class EventoView:

    def mostrar_menu(self):
        print("\n" + "=" * 52)
        print("           GESTIÓN DE EVENTOS (HOTELPRO)")
        print("=" * 52)
        print("1. Listar todos los eventos")
        print("2. Buscar evento por ID")
        print("3. Registrar nuevo evento")
        print("4. Actualizar evento")
        print("5. Eliminar evento")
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

        raw_dt = actual.get("fecha_hora_inicio")
        if raw_dt is not None and str(raw_dt).strip():
            texto_dt = str(raw_dt).strip()
            partes = texto_dt.replace("T", " ").split(" ")
            if "fecha_inicio" not in actual:
                actual["fecha_inicio"] = partes[0]
            if "hora_inicio" not in actual and len(partes) > 1 and partes[1]:
                hh_mm = partes[1].split(":")
                actual["hora_inicio"] = (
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
            data["id_evento"] = pedir("ID Evento", "id_evento", requerido=True)

        data["tipo_evento"] = pedir("Tipo de evento", "tipo_evento", requerido=True)
        data["fecha_inicio"] = pedir("Fecha inicio (YYYY-MM-DD)", "fecha_inicio", requerido=True)
        data["hora_inicio"] = pedir("Hora inicio (HH:MM)", "hora_inicio", requerido=True)
        data["duracion"] = pedir("Duración (horas)", "duracion", requerido=True)
        data["numero_asistentes"] = pedir("Número de asistentes", "numero_asistentes", requerido=True)
        data["montaje_solicitado"] = pedir(
            "Montaje solicitado",
            "montaje_solicitado",
            requerido=False,
            limpiar_con_guion=True,
        )
        data["precio_total"] = pedir("Precio total", "precio_total", requerido=True)
        data["estado_evento"] = pedir("Estado del evento", "estado_evento", requerido=True)
        data["id_cliente"] = pedir("ID Cliente", "id_cliente", requerido=True)
        data["id_salon"] = pedir("ID Salón", "id_salon", requerido=True)
        return data

    def pedir_id_evento(self, accion: str = "consultar") -> str:
        while True:
            id_val = input(f"Ingrese el ID del evento a {accion}: ").strip()
            if id_val:
                return id_val
            print("  -> Debe ingresar un ID válido.")

    def confirmar_eliminacion(self, id_evento) -> bool:
        resp = input(f"¿Seguro que desea eliminar el evento con ID {id_evento}? (s/n): ").strip().lower()
        return resp in ("s", "si", "sí")

    def mostrar_detalle_evento(self, evento: dict):
        print("\n" + "=" * 60)
        print("                  DETALLE DE EVENTO")
        print("=" * 60)
        print(f"ID Evento          : {evento.get('id_evento')}")
        print(f"Tipo de evento     : {evento.get('tipo_evento') or 'N/A'}")
        print(
            f"Fecha/hora inicio  : "
            f"{evento.get('fecha_hora_inicio') if evento.get('fecha_hora_inicio') is not None else 'N/A'}"
        )
        print(
            f"Duración           : "
            f"{evento.get('duracion') if evento.get('duracion') is not None else 'N/A'}"
        )
        print(
            f"Número asistentes  : "
            f"{evento.get('numero_asistentes') if evento.get('numero_asistentes') is not None else 'N/A'}"
        )
        print(f"Montaje solicitado : {evento.get('montaje_solicitado') or 'N/A'}")
        print(
            f"Precio total       : "
            f"{evento.get('precio_total') if evento.get('precio_total') is not None else 'N/A'}"
        )
        print(f"Estado del evento  : {evento.get('estado_evento') or 'N/A'}")
        print(
            f"ID Cliente         : "
            f"{evento.get('id_cliente') if evento.get('id_cliente') is not None else 'N/A'}"
        )
        print(
            f"ID Salón           : "
            f"{evento.get('id_salon') if evento.get('id_salon') is not None else 'N/A'}"
        )
        print("=" * 60)

    def set_tree_data(self, rows):
        print("\n--- LISTA DE EVENTOS ---")
        if not rows:
            print("No hay eventos registrados.")
            return

        encabezados = [
            f"{'ID':<5}",
            f"{'Tipo Evento':<18}",
            f"{'Fecha/Hora Inicio':<20}",
            f"{'Duración':<10}",
            f"{'Asistentes':<11}",
            f"{'Montaje':<20}",
            f"{'Precio Total':<13}",
            f"{'Estado':<15}",
            f"{'Cliente':<8}",
            f"{'Salón':<7}",
        ]
        linea = " | ".join(encabezados)
        print(linea)
        print("-" * len(linea))

        for row in rows:
            (
                id_ev,
                tipo,
                f_inicio,
                duracion,
                asistentes,
                montaje,
                precio,
                estado,
                id_cli,
                id_sal,
            ) = row[:10]

            fila = [
                f"{str(id_ev or ''):<5}",
                f"{str(tipo or 'N/A'):<18}",
                f"{str(f_inicio if f_inicio is not None else 'N/A'):<20}",
                f"{str(duracion if duracion is not None else 'N/A'):<10}",
                f"{str(asistentes if asistentes is not None else 'N/A'):<11}",
                f"{str(montaje or 'N/A'):<20}",
                f"{str(precio if precio is not None else 'N/A'):<13}",
                f"{str(estado or 'N/A'):<15}",
                f"{str(id_cli if id_cli is not None else 'N/A'):<8}",
                f"{str(id_sal if id_sal is not None else 'N/A'):<7}",
            ]
            print(" | ".join(fila))