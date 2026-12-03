from models.database import DatabaseConnector


class SalonModel:

    def __init__(self, db: DatabaseConnector):
        self.db = db

    def get_all(self):
        return self.db.call_procedure("sp_GetAllSalones")

    def get_by_id(self, salon_id: int):
        return self.db.call_procedure("sp_GetSalonById", (salon_id,))

    def insert(
        self,
        nombre_salon,
        ubicacion_en_hotel,
        capacidad_maxima,
        tamano_m2,
        id_hotel,
    ):
        return self.db.call_procedure(
            "sp_InsertSalon",
            (
                nombre_salon,
                ubicacion_en_hotel,
                capacidad_maxima,
                tamano_m2,
                id_hotel,
            ),
        )

    def update(
        self,
        salon_id: int,
        nombre_salon,
        ubicacion_en_hotel,
        capacidad_maxima,
        tamano_m2,
        id_hotel,
    ):
        return self.db.call_procedure(
            "sp_UpdateSalon",
            (
                salon_id,
                nombre_salon,
                ubicacion_en_hotel,
                capacidad_maxima,
                tamano_m2,
                id_hotel,
            ),
        )

    def delete(self, salon_id: int):
        return self.db.call_procedure("sp_DeleteSalon", (salon_id,))