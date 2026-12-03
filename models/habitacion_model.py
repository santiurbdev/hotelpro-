from models.database import DatabaseConnector


class HabitacionModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllHabitaciones")

    def get_by_id(self, habitacion_id: int):
        return self.db.call_procedure("sp_GetHabitacionById", (habitacion_id,))

    def insert(
        self,
        numero_habitacion,
        piso,
        orientacion,
        estado_actual,
        caracteristicas_especiales,
        tarifa_base,
        id_hotel,
        id_tipo_habitacion,
    ):
        return self.db.call_procedure(
            "sp_InsertHabitacion",
            (
                numero_habitacion,
                piso,
                orientacion,
                estado_actual,
                caracteristicas_especiales,
                tarifa_base,
                id_hotel,
                id_tipo_habitacion,
            ),
        )

    def update(
        self,
        habitacion_id: int,
        numero_habitacion,
        piso,
        orientacion,
        estado_actual,
        caracteristicas_especiales,
        tarifa_base,
        id_hotel,
        id_tipo_habitacion,
    ):
        return self.db.call_procedure(
            "sp_UpdateHabitacion",
            (
                habitacion_id,
                numero_habitacion,
                piso,
                orientacion,
                estado_actual,
                caracteristicas_especiales,
                tarifa_base,
                id_hotel,
                id_tipo_habitacion,
            ),
        )

    def delete(self, habitacion_id: int):
        return self.db.call_procedure("sp_DeleteHabitacion", (habitacion_id,))