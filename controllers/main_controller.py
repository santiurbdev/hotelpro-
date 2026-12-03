"""
controllers/main_controller.py
─────────────────────────────────
CONTROLADOR principal de HotelPro (consola): crea la conexión a BD,
valida el estado inicial y gestiona los controladores por entidad.
"""

from models.database import DatabaseConnector
from controllers.cliente_controller import ClienteController
from controllers.hotel_controller import HotelController
from controllers.salon_controller import SalonController
from controllers.habitacion_controller import HabitacionController
from controllers.empleado_controller import EmpleadoController
from controllers.reserva_controller import ReservaController
from controllers.checkin_checkout_controller import CheckinCheckoutController
from controllers.consumo_servicio_controller import ConsumoServicioController
from controllers.evento_controller import EventoController


class MainController:

    def __init__(self, db_config: dict):
        self.db = DatabaseConnector(db_config)

        ok, err = self.db.connect()
        if not ok:
            print(f"\n[ERROR DE CONEXIÓN] No se pudo conectar a la base de datos:\n{err}")
            raise SystemExit(1)

        self.cliente_controller = ClienteController(self.db)
        self.hotel_controller = HotelController(self.db)
        self.salon_controller = SalonController(self.db)
        self.habitacion_controller = HabitacionController(self.db)
        self.empleado_controller = EmpleadoController(self.db)
        self.reserva_controller = ReservaController(self.db)
        self.checkin_checkout_controller = CheckinCheckoutController(self.db)
        self.consumo_servicio_controller = ConsumoServicioController(self.db)
        self.evento_controller = EventoController(self.db)

    def _mostrar_menu(self):
        print("\n" + "=" * 45)
        print("        SISTEMA HOTELPRO (CONSOLA)")
        print("=" * 45)
        print("1. Gestión de Clientes")
        print("2. Gestión de Hoteles")
        print("3. Gestión de Salones")
        print("4. Gestión de Habitaciones")
        print("5. Gestión de Empleados")
        print("6. Gestión de Reservas")
        print("7. Gestión de Checkins")
        print("8. Gestión de Consumos")
        print("9. Gestión de Eventos")
        print("0. Salir")
        print("=" * 45)

    def on_closing(self):
        self.db.disconnect()

    def run(self):
        try:
            while True:
                self._mostrar_menu()
                opcion = input("Seleccione una opción: ").strip()

                if opcion == "1":
                    self.cliente_controller.ejecutar()
                elif opcion == "2":
                    self.hotel_controller.ejecutar()
                elif opcion == "3":
                    self.salon_controller.ejecutar()
                elif opcion == "4":
                    self.habitacion_controller.ejecutar()
                elif opcion == "5":
                    self.empleado_controller.ejecutar()
                elif opcion == "6":
                    self.reserva_controller.ejecutar()
                elif opcion == "7":
                    self.checkin_checkout_controller.ejecutar()
                elif opcion == "8":
                    self.consumo_servicio_controller.ejecutar()
                elif opcion == "9":
                    self.evento_controller.ejecutar()

                elif opcion == "0":
                    print("\nSaliendo de HotelPro...")
                    break
                else:
                    print("\n[ERROR] Opción no válida. Intente nuevamente.")
        finally:
            self.on_closing()