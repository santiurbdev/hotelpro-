from models.consumo_servicio_model import ConsumoServicioModel
from views.consumo_servicio_view import ConsumoServicioView
from utils.validators import validate_numeric, validate_datetime_parts

TREE_KEYS = [
    "id_consumo",
    "fecha_hora_consumo",
    "cantidad",
    "precio_aplicado",
    "observaciones",
    "id_cliente",
    "id_habitacion",
    "id_servicio_adicional",
    "id_empleado",
]

FULL_KEYS = [
    "id_consumo",
    "fecha_hora_consumo",
    "cantidad",
    "precio_aplicado",
    "observaciones",
    "id_cliente",
    "id_habitacion",
    "id_servicio_adicional",
    "id_empleado",
]


class ConsumoServicioController:

    def __init__(self, db, view: ConsumoServicioView | None = None):
        self.model = ConsumoServicioModel(db)
        self.view = view if view is not None else ConsumoServicioView()

    def ejecutar(self):

        while True:
            opcion = self.view.mostrar_menu()

            if opcion == "1":
                self.cargar_lista()
                self.view.pausar()
            elif opcion == "2":
                self.buscar()
                self.view.pausar()
            elif opcion == "3":
                self.guardar()
                self.view.pausar()
            elif opcion == "4":
                self.actualizar()
                self.view.pausar()
            elif opcion == "5":
                self.eliminar()
                self.view.pausar()
            elif opcion == "0":
                self.view.mostrar_mensaje("Saliendo de gestión de consumo de servicios...")
                break
            else:
                self.view.mostrar_error("Opción no válida. Intente nuevamente.")
                self.view.pausar()

    def guardar(self):
        data = self.view.get_form_data(incluir_id=False)
        ok_datos, payload = self._validar_y_preparar_datos(data)
        if not ok_datos:
            return

        success, result = self.model.insert(*payload)

        if success:
            self.view.mostrar_mensaje("Consumo de servicio guardado correctamente.")
            self.limpiar()
            self.cargar_lista()
        else:
            self.view.mostrar_error(f"Error al guardar: {result}")

    def actualizar(self):
        raw_id = self.view.pedir_id_consumo("actualizar")
        ok, consumo_id = validate_numeric(raw_id)
        if not ok or consumo_id is None:
            self.view.mostrar_error("Ingresa un id_consumo válido.")
            return

        ok_get, encontrado = self.model.get_by_id(consumo_id)
        if not ok_get:
            self.view.mostrar_error(f"Error al consultar el consumo: {encontrado}")
            return

        if not encontrado:
            self.view.mostrar_mensaje("Consumo de servicio no encontrado.")
            return

        actuales = self._fila_a_diccionario(encontrado[0])
        data = self.view.get_form_data(incluir_id=False, valores_actuales=actuales)
        ok_datos, payload = self._validar_y_preparar_datos(data)
        if not ok_datos:
            return

        success, result = self.model.update(consumo_id, *payload)

        if success:
            self.view.mostrar_mensaje("Consumo de servicio actualizado.")
            self.cargar_lista()
        else:
            self.view.mostrar_error(f"Error al actualizar: {result}")

    def eliminar(self):
        raw_id = self.view.pedir_id_consumo("eliminar")
        ok, consumo_id = validate_numeric(raw_id)
        if not ok or consumo_id is None:
            self.view.mostrar_error("Ingresa un id_consumo válido.")
            return

        if not self.view.confirmar_eliminacion(consumo_id):
            return

        success, result = self.model.delete(consumo_id)
        if success:
            self.view.mostrar_mensaje("Consumo de servicio eliminado.")
            self.limpiar()
            self.cargar_lista()
        else:
            self.view.mostrar_error(f"Error al eliminar: {result}")

    def buscar(self):
        raw_id = self.view.pedir_id_consumo("consultar")
        ok, consumo_id = validate_numeric(raw_id)
        if not ok or consumo_id is None:
            self.view.mostrar_error("Ingresa un id_consumo válido.")
            return

        success, result = self.model.get_by_id(consumo_id)
        if not success:
            self.view.mostrar_error(f"Error al buscar consumo: {result}")
            return

        if not result:
            self.view.mostrar_mensaje("Consumo de servicio no encontrado.")
            return

        consumo_dict = self._fila_a_diccionario(result[0])
        if hasattr(self.view, "mostrar_detalle_consumo"):
            self.view.mostrar_detalle_consumo(consumo_dict)
        else:
            self.view.set_tree_data(result)

    def limpiar(self):
        if hasattr(self.view, "clear_form"):
            self.view.clear_form()

    def cargar_lista(self):
        success, result = self.model.get_all()
        if success:
            self.view.set_tree_data(result)
        else:
            self.view.mostrar_error(f"No se pudo cargar la lista: {result}")

    def on_select(self, event=None):
        values = self.view.get_selected_tree_values()
        if values:
            self.view.set_form_data(dict(zip(TREE_KEYS, values)))

    # ── Helpers internos ────────────────────────────────────────
    def _fila_a_diccionario(self, fila) -> dict:
        if len(fila) >= len(FULL_KEYS):
            return dict(zip(FULL_KEYS, fila))
        return dict(zip(TREE_KEYS, fila))

    def _validar_y_preparar_datos(self, data: dict):
        ok_fecha, fecha_hora_consumo = validate_datetime_parts(
            data.get("fecha_consumo"),
            data.get("hora_consumo"),
            required=True,
        )
        if not ok_fecha:
            self.view.mostrar_error(fecha_hora_consumo)
            return False, None

        ok_cant, cantidad = self._validar_entero_requerido(
            data.get("cantidad"), "cantidad"
        )
        if not ok_cant:
            return False, None

        if cantidad <= 0:
            self.view.mostrar_error("La cantidad debe ser mayor que cero.")
            return False, None

        ok_precio, precio_aplicado = self._validar_decimal_requerido(
            data.get("precio_aplicado"), "precio aplicado"
        )
        if not ok_precio:
            return False, None

        if precio_aplicado < 0:
            self.view.mostrar_error("El precio aplicado no puede ser negativo.")
            return False, None

        ok_cli, id_cliente = self._validar_entero_requerido(
            data.get("id_cliente"), "ID Cliente"
        )
        if not ok_cli:
            return False, None

        ok_hab, id_habitacion = self._validar_entero_requerido(
            data.get("id_habitacion"), "ID Habitación"
        )
        if not ok_hab:
            return False, None

        ok_serv, id_servicio_adicional = self._validar_entero_requerido(
            data.get("id_servicio_adicional"), "ID Servicio Adicional"
        )
        if not ok_serv:
            return False, None

        ok_emp, id_empleado = self._validar_entero_requerido(
            data.get("id_empleado"), "ID Empleado"
        )
        if not ok_emp:
            return False, None

        payload = (
            fecha_hora_consumo,
            cantidad,
            precio_aplicado,
            data.get("observaciones"),
            id_cliente,
            id_habitacion,
            id_servicio_adicional,
            id_empleado,
        )
        return True, payload

    def _validar_entero_requerido(self, valor, etiqueta: str):
        ok, num = validate_numeric(valor)
        if not ok or num is None:
            self.view.mostrar_error(f"Ingresa un valor numérico válido para {etiqueta}.")
            return False, None
        return True, int(num)

    def _validar_decimal_requerido(self, valor, etiqueta: str):
        if valor is None or str(valor).strip() == "":
            self.view.mostrar_error(f"Ingresa un valor numérico válido para {etiqueta}.")
            return False, None
        try:
            limpio = str(valor).strip().replace(",", ".")
            num = float(limpio)
            return True, num
        except ValueError:
            self.view.mostrar_error(f"Ingresa un valor numérico válido para {etiqueta}.")
            return False, None