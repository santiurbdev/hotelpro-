from models.database import DatabaseConnector


class ConsumoServicioModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllConsumoServicio")

    def get_by_id(self, consumo_id: int):
        return self.db.call_procedure("sp_GetConsumoServicioById", (consumo_id,))

    def insert(
        self,
        fecha_hora_consumo,
        cantidad,
        precio_aplicado,
        observaciones,
        id_cliente,
        id_habitacion,
        id_servicio_adicional,
        id_empleado,
    ):
        return self.db.call_procedure(
            "sp_InsertConsumoServicio",
            (
                fecha_hora_consumo,
                cantidad,
                precio_aplicado,
                observaciones,
                id_cliente,
                id_habitacion,
                id_servicio_adicional,
                id_empleado,
            ),
        )

    def update(
        self,
        consumo_id: int,
        fecha_hora_consumo,
        cantidad,
        precio_aplicado,
        observaciones,
        id_cliente,
        id_habitacion,
        id_servicio_adicional,
        id_empleado,
    ):
        return self.db.call_procedure(
            "sp_UpdateConsumoServicio",
            (
                consumo_id,
                fecha_hora_consumo,
                cantidad,
                precio_aplicado,
                observaciones,
                id_cliente,
                id_habitacion,
                id_servicio_adicional,
                id_empleado,
            ),
        )

    def delete(self, consumo_id: int):
        return self.db.call_procedure("sp_DeleteConsumoServicio", (consumo_id,))