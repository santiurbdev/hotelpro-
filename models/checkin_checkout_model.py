from models.database import DatabaseConnector


class CheckinCheckoutModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllCheckinCheckout")

    def get_by_id(self, checkin_checkout_id: int):
        return self.db.call_procedure("sp_GetCheckinCheckoutById", (checkin_checkout_id,))

    def insert(
        self,
        fecha_hora_llegada_real,
        fecha_hora_salida_real,
        forma_pago,
        deposito_garantia,
        observaciones,
        id_reserva,
        id_habitacion,
        id_empleado,
    ):
        return self.db.call_procedure(
            "sp_InsertCheckinCheckout",
            (
                fecha_hora_llegada_real,
                fecha_hora_salida_real,
                forma_pago,
                deposito_garantia,
                observaciones,
                id_reserva,
                id_habitacion,
                id_empleado,
            ),
        )

    def update(
        self,
        checkin_checkout_id: int,
        fecha_hora_llegada_real,
        fecha_hora_salida_real,
        forma_pago,
        deposito_garantia,
        observaciones,
        id_reserva,
        id_habitacion,
        id_empleado,
    ):
        return self.db.call_procedure(
            "sp_UpdateCheckinCheckout",
            (
                checkin_checkout_id,
                fecha_hora_llegada_real,
                fecha_hora_salida_real,
                forma_pago,
                deposito_garantia,
                observaciones,
                id_reserva,
                id_habitacion,
                id_empleado,
            ),
        )

    def delete(self, checkin_checkout_id: int):
        return self.db.call_procedure("sp_DeleteCheckinCheckout", (checkin_checkout_id,))