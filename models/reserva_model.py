from models.database import DatabaseConnector


class ReservaModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllReservas")

    def get_by_id(self, reserva_id: int):
        return self.db.call_procedure("sp_GetReservaById", (reserva_id,))

    def insert(
        self,
        fecha_creacion,
        fecha_llegada,
        fecha_salida,
        numero_noches,
        numero_adultos,
        numero_ninos,
        deposito_recibido,
        metodo_pago_deposito,
        solicitudes_especiales,
        estado_reserva,
        id_cliente,
        id_tipo_habitacion,
        id_tarifa,
    ):
        return self.db.call_procedure(
            "sp_InsertReserva",
            (
                fecha_creacion,
                fecha_llegada,
                fecha_salida,
                numero_noches,
                numero_adultos,
                numero_ninos,
                deposito_recibido,
                metodo_pago_deposito,
                solicitudes_especiales,
                estado_reserva,
                id_cliente,
                id_tipo_habitacion,
                id_tarifa,
            ),
        )

    def update(
        self,
        reserva_id: int,
        fecha_creacion,
        fecha_llegada,
        fecha_salida,
        numero_noches,
        numero_adultos,
        numero_ninos,
        deposito_recibido,
        metodo_pago_deposito,
        solicitudes_especiales,
        estado_reserva,
        id_cliente,
        id_tipo_habitacion,
        id_tarifa,
    ):
        return self.db.call_procedure(
            "sp_UpdateReserva",
            (
                reserva_id,
                fecha_creacion,
                fecha_llegada,
                fecha_salida,
                numero_noches,
                numero_adultos,
                numero_ninos,
                deposito_recibido,
                metodo_pago_deposito,
                solicitudes_especiales,
                estado_reserva,
                id_cliente,
                id_tipo_habitacion,
                id_tarifa,
            ),
        )

    def delete(self, reserva_id: int):
        return self.db.call_procedure("sp_DeleteReserva", (reserva_id,))